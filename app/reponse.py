"""Format de réponse commun à toutes les routes de l'API."""

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

VERSION = "1.1.0"


def reponse(resultat):
    """Construit une réponse réussie au format commun."""
    return {"resultat": resultat, "erreur": None, "version": VERSION}


def reponse_erreur(message: str) -> dict:
    """Construit une réponse d'erreur au format commun."""
    return {"resultat": None, "erreur": message, "version": VERSION}


async def _gerer_http_exception(request: Request, exc: StarletteHTTPException):
    return JSONResponse(
        status_code=exc.status_code, content=reponse_erreur(str(exc.detail))
    )


async def _gerer_validation(request: Request, exc: RequestValidationError):
    erreur = exc.errors()[0]
    champ = erreur["loc"][-1]
    message = f"paramètre '{champ}' invalide : {erreur['msg']}"
    return JSONResponse(status_code=422, content=reponse_erreur(message))


def installer_format_erreurs(app: FastAPI) -> None:
    """Fait passer toutes les erreurs de l'application au format commun."""
    app.add_exception_handler(StarletteHTTPException, _gerer_http_exception)
    app.add_exception_handler(RequestValidationError, _gerer_validation)
