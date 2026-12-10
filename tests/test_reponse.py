from fastapi.testclient import TestClient

from app.main import app
from app.reponse import VERSION, reponse, reponse_erreur

client = TestClient(app)


def test_reponse_normal():
    assert reponse(42) == {"resultat": 42, "erreur": None, "version": VERSION}


def test_reponse_limite_resultat_nul():
    assert reponse(0) == {"resultat": 0, "erreur": None, "version": "1.1.0"}


def test_reponse_erreur():
    assert reponse_erreur("oups") == {
        "resultat": None,
        "erreur": "oups",
        "version": VERSION,
    }


def test_erreur_400_au_format_commun():
    r = client.get("/math/factorielle?n=-1")
    assert r.status_code == 400
    assert r.json() == reponse_erreur("n doit être positif ou nul")


def test_parametre_invalide_au_format_commun():
    r = client.get("/math/factorielle?n=abc")
    assert r.status_code == 422
    assert r.json()["resultat"] is None
    assert "n" in r.json()["erreur"]


def test_route_inconnue_au_format_commun():
    r = client.get("/route/inexistante")
    assert r.status_code == 404
    assert r.json()["resultat"] is None
    assert r.json()["erreur"] == "Not Found"
