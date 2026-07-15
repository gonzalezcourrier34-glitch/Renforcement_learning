"""
# Application principale Eagle-1

Ce module constitue le point d'entrée de l'API FastAPI du projet Eagle-1.

## Rôle du module

Il est responsable de :

- créer l'application FastAPI ;
- configurer les informations générales de l'API ;
- enregistrer les différentes routes ;
- exposer le dossier des fichiers statiques.

## Routes enregistrées

L'application regroupe trois ensembles de routes :

- prédiction de l'agent ;
- simulation LunarLander ;
- monitoring des performances.

## Ressources statiques

Le dossier `static` est utilisé pour stocker les fichiers générés
par le backend, notamment l'animation GIF de la dernière simulation.
"""

from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse

from api.routes_prediction import router as prediction_router
from api.routes_simulation import router as simulation_router
from api.routes_monitoring import router as monitoring_router

from config.settings import API_TITLE, API_DESCRIPTION, API_VERSION


# =============================================================================
# Initialisation des ressources
# =============================================================================

# Création du dossier destiné à contenir les fichiers statiques.
# Le dossier est créé uniquement s'il n'existe pas déjà.
Path("static").mkdir(exist_ok=True)


# =============================================================================
# Création de l'application FastAPI
# =============================================================================

# Initialisation de l'application avec les informations générales
# définies dans le fichier de configuration.
app = FastAPI(
    title=API_TITLE,
    description=API_DESCRIPTION,
    version=API_VERSION
)

# =============================================================================
# Route d'accueil
# =============================================================================

@app.get(
    "/",
    include_in_schema=False,
)
async def root():
    """
    Redirige automatiquement vers la documentation Swagger.
    """
    return RedirectResponse(
        url="/docs"
    )
    
# =============================================================================
# Déclaration des fichiers statiques
# =============================================================================

# Rend le dossier "static" accessible depuis l'extérieur.
# Il permet notamment d'afficher le GIF généré après une simulation.
app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)


# =============================================================================
# Enregistrement des routes
# =============================================================================

# Routes de prédiction utilisant le modèle PPO.
app.include_router(prediction_router)

# Routes permettant de lancer une simulation complète.
app.include_router(simulation_router)

# Routes fournissant les données de monitoring.
app.include_router(monitoring_router)