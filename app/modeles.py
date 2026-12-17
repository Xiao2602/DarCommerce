from pydantic import BaseModel


class Commande(BaseModel):
    id_commande: str
    date_commande: str
    region: str
    canal: str
    categorie: str
    montant_mad: float
    delai_livraison_j: int
    transporteur: str
    retour: bool
    note_client: int | None = None


class PageCommandes(BaseModel):
    total: int
    page: int
    taille_page: int
    commandes: list[Commande]


class StatDelai(BaseModel):
    region: str
    mois: str
    delai_moyen_j: float
    nb_commandes: int


class StatRegion(BaseModel):
    region: str
    delai_moyen_j: float
    note_moyenne: float | None
    taux_retour: float
    nb_commandes: int


class Erreur(BaseModel):
    detail: str
