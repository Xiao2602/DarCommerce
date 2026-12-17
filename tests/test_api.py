from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_sante():
    r = client.get("/sante")
    assert r.status_code == 200
    assert r.json()["nb_commandes"] == 14455


def test_commande_existante():
    premier = client.get("/commandes", params={"taille_page": 1}).json()["commandes"][0]
    r = client.get(f"/commandes/{premier['id_commande']}")
    assert r.status_code == 200
    assert r.json()["region"] == premier["region"]


def test_commande_inconnue():
    assert client.get("/commandes/DC000000").status_code == 404


def test_filtre_region():
    r = client.get("/commandes", params={"region": "Marrakech-Safi", "taille_page": 5}).json()
    assert r["total"] > 0
    assert all(c["region"] == "Marrakech-Safi" for c in r["commandes"])


def test_pagination_invalide():
    assert client.get("/commandes", params={"page": 0}).status_code == 422


def test_stats_delais_marrakech():
    stats = {s["mois"]: s["delai_moyen_j"] for s in client.get("/stats/delais", params={"region": "Marrakech-Safi"}).json()}
    assert stats["2025-12"] > 2 * stats["2025-03"]


def test_stats_regions():
    r = client.get("/stats/regions", params={"mois_debut": "2025-07"}).json()
    assert len(r) == 6
