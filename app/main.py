from fastapi import FastAPI

from app import conversion, math_outils
from app.reponse import installer_format_erreurs, reponse
from app.routes import texte

app = FastAPI(title="API de petits outils", version="1.1.0")
installer_format_erreurs(app)


@app.get("/sante")
def sante():
    return reponse("ok")


# Routeurs des modules (un par membre)
app.include_router(math_outils.router)
app.include_router(texte.router)
app.include_router(conversion.router)
# app.include_router(validation.router)