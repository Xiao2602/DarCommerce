"""Chargement et nettoyage des commandes DarCommerce (fichier CSV)."""
import os
from functools import lru_cache
from pathlib import Path

import pandas as pd

CHEMIN_PAR_DEFAUT = Path(__file__).resolve().parent.parent / "data" / "darcommerce_commandes_2025.csv"


@lru_cache(maxsize=1)
def charger_commandes() -> pd.DataFrame:
    chemin = Path(os.environ.get("DARCOMMERCE_DATA", CHEMIN_PAR_DEFAUT))
    df = pd.read_csv(chemin, parse_dates=["date_commande"])
    df = (
        df.drop_duplicates()
        .query("delai_livraison_j > 0")
        .assign(
            region=lambda d: d["region"].replace({"Casa-Settat": "Casablanca-Settat"}),
            mois=lambda d: d["date_commande"].dt.strftime("%Y-%m"),
        )
        .reset_index(drop=True)
    )
    return df
