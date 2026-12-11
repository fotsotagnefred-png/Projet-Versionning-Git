from fastapi import APIRouter

from app.erreurs import erreur_400
from app.outils.texte import compter_voyelles, est_palindrome, inverser

router = APIRouter(prefix="/texte", tags=["texte"])


@router.get("/est_palindrome/{mot}")
def route_est_palindrome(mot: str):
    try:
        return {"mot": mot, "resultat": est_palindrome(mot)}
    except ValueError as e:
        erreur_400(str(e))


@router.get("/compter_voyelles/{texte}")
def route_compter_voyelles(texte: str):
    try:
        return {"texte": texte, "resultat": compter_voyelles(texte)}
    except ValueError as e:
        erreur_400(str(e))


@router.get("/inverser/{texte}")
def route_inverser(texte: str):
    try:
        return {"texte": texte, "resultat": inverser(texte)}
    except ValueError as e:
        erreur_400(str(e))