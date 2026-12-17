import math

from fastapi import FastAPI, HTTPException

from app.donnees import charger_commandes
from app.modeles import Commande, PageCommandes, StatDelai, StatRegion

app = FastAPI(title="DarCommerce API", version="0.3.0")


def _vers_commande(ligne) -> Commande:
    note = ligne["note_client"]
    return Commande(
        id_commande=ligne["id_commande"],
        date_commande=ligne["date_commande"].date().isoformat(),
        region=ligne["region"],
        canal=ligne["canal"],
        categorie=ligne["categorie"],
        montant_mad=float(ligne["montant_mad"]),
        delai_livraison_j=int(ligne["delai_livraison_j"]),
        transporteur=ligne["transporteur"],
        retour=bool(ligne["retour"]),
        note_client=None if (note is None or (isinstance(note, float) and math.isnan(note))) else int(note),
    )


@app.get("/sante")
def sante():
    return {"statut": "ok", "nb_commandes": len(charger_commandes())}


@app.get("/commandes/{id_commande}", response_model=Commande)
def lire_commande(id_commande: str):
    df = charger_commandes()
    res = df[df["id_commande"] == id_commande]
    if res.empty:
        raise HTTPException(status_code=404, detail="Commande introuvable")
    return _vers_commande(res.iloc[0])


@app.get("/commandes", response_model=PageCommandes)
def lister_commandes(region: str | None = None, mois: str | None = None, page: int = 1, taille_page: int = 50):
    if page < 1 or not 1 <= taille_page <= 500:
        raise HTTPException(status_code=422, detail="page >= 1 et 1 <= taille_page <= 500")
    df = charger_commandes()
    if region:
        df = df[df["region"] == region]
    if mois:
        df = df[df["mois"] == mois]
    debut = (page - 1) * taille_page
    extrait = df.iloc[debut:debut + taille_page]
    return PageCommandes(total=len(df), page=page, taille_page=taille_page,
                         commandes=[_vers_commande(l) for _, l in extrait.iterrows()])


@app.get("/stats/delais", response_model=list[StatDelai])
def stats_delais(region: str | None = None):
    df = charger_commandes()
    if region:
        df = df[df["region"] == region]
        if df.empty:
            raise HTTPException(status_code=404, detail="Region inconnue")
    g = df.groupby(["region", "mois"]).agg(delai_moyen_j=("delai_livraison_j", "mean"),
                                           nb_commandes=("id_commande", "count")).reset_index()
    return [StatDelai(region=r.region, mois=r.mois, delai_moyen_j=round(r.delai_moyen_j, 2),
                      nb_commandes=int(r.nb_commandes)) for r in g.itertuples()]


@app.get("/stats/regions", response_model=list[StatRegion])
def stats_regions(mois_debut: str | None = None, mois_fin: str | None = None):
    df = charger_commandes()
    if mois_debut:
        df = df[df["mois"] >= mois_debut]
    if mois_fin:
        df = df[df["mois"] <= mois_fin]
    g = df.groupby("region").agg(delai_moyen_j=("delai_livraison_j", "mean"), note_moyenne=("note_client", "mean"),
                                 taux_retour=("retour", "mean"), nb_commandes=("id_commande", "count")).reset_index()
    return [StatRegion(region=r.region, delai_moyen_j=round(r.delai_moyen_j, 2),
                       note_moyenne=None if math.isnan(r.note_moyenne) else round(r.note_moyenne, 2),
                       taux_retour=round(r.taux_retour, 3), nb_commandes=int(r.nb_commandes)) for r in g.itertuples()]
