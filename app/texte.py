import unicodedata

from fastapi import APIRouter

from app.erreurs import erreur_400
from app.reponse import reponse

router = APIRouter(prefix="/texte", tags=["texte"])


def est_palindrome(mot: str) -> bool:
    nettoye = "".join(c.lower() for c in mot if c.isalnum())
    if not nettoye:
        erreur_400("Le mot ne peut pas être vide")
    return nettoye == nettoye[::-1]


@router.get("/est_palindrome/{mot}")
def route_est_palindrome(mot: str):
    return reponse(est_palindrome(mot))


def inverser(texte: str) -> str:
    if not texte.strip():
        erreur_400("Le texte ne peut pas être vide")
    return texte[::-1]


@router.get("/inverser/{texte}")
def route_inverser(texte: str):
    return reponse(inverser(texte))


def compter_voyelles(texte: str) -> int:
    if not texte.strip():
        erreur_400("Le texte ne peut pas être vide")
    sans_accents = unicodedata.normalize("NFD", texte.lower())
    return sum(1 for c in sans_accents if c in "aeiou")


@router.get("/compter_voyelles/{texte}")
def route_compter_voyelles(texte: str):
    return reponse(compter_voyelles(texte))


def compter_mots(texte: str) -> int:
    if not texte.strip():
        erreur_400("Le texte ne peut pas être vide")
    return len(texte.split())


@router.get("/compter_mots/{texte}")
def route_compter_mots(texte: str):
    return reponse(compter_mots(texte))
