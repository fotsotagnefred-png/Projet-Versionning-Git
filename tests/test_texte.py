import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.outils.texte import compter_voyelles, est_palindrome, inverser

client = TestClient(app)


def test_est_palindrome_normal():
    assert est_palindrome("kayak") is True
    assert est_palindrome("bonjour") is False


def test_est_palindrome_limite():
    assert est_palindrome("a") is True
    assert est_palindrome("Ressasser") is True


def test_est_palindrome_erreur():
    with pytest.raises(ValueError):
        est_palindrome("")


def test_route_est_palindrome():
    r = client.get("/texte/est_palindrome/kayak")
    assert r.status_code == 200
    assert r.json() == {"mot": "kayak", "resultat": True}


def test_route_est_palindrome_erreur():
    r = client.get("/texte/est_palindrome/%20")
    assert r.status_code == 400


def test_compter_voyelles_normal():
    assert compter_voyelles("bonjour") == 3


def test_compter_voyelles_limite():
    assert compter_voyelles("Éléphant") == 3
    assert compter_voyelles("bcd") == 0


def test_compter_voyelles_erreur():
    with pytest.raises(ValueError):
        compter_voyelles("")


def test_route_compter_voyelles():
    r = client.get("/texte/compter_voyelles/bonjour")
    assert r.status_code == 200
    assert r.json() == {"texte": "bonjour", "resultat": 3}


def test_route_compter_voyelles_erreur():
    r = client.get("/texte/compter_voyelles/%20")
    assert r.status_code == 400


def test_inverser_normal():
    assert inverser("abc") == "cba"


def test_inverser_limite():
    assert inverser("a") == "a"
    assert inverser("Été") == "étÉ"


def test_inverser_erreur():
    with pytest.raises(ValueError):
        inverser("")


def test_route_inverser():
    r = client.get("/texte/inverser/abc")
    assert r.status_code == 200
    assert r.json() == {"texte": "abc", "resultat": "cba"}


def test_route_inverser_erreur():
    r = client.get("/texte/inverser/%20")
    assert r.status_code == 400