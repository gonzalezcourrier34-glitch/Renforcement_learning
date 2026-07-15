"""
# Modèles de données Eagle-1

Ce module regroupe les modèles **Pydantic** utilisés par l'API FastAPI.

## Rôle du module

Ces modèles permettent de :

- valider automatiquement les données reçues par l'API ;
- documenter les endpoints dans Swagger/OpenAPI ;
- garantir un format cohérent des requêtes et des réponses.

## Modèles disponibles

- `Observation` : observation de l'environnement LunarLander.
- `Prediction` : action prédite par le modèle.
- `StepInfo` : informations d'une étape de simulation.
- `SimulationResult` : résultat complet d'une simulation.
"""

from pydantic import BaseModel, Field


class Observation(BaseModel):
    """
    Observation fournie au modèle de prédiction.

    Une observation LunarLander est composée de huit valeurs
    représentant l'état courant de l'environnement.

    Attributes
    ----------
    observation : list[float]
        Liste contenant les huit variables observées.
    """

    observation: list[float] = Field(
        min_length=8,
        max_length=8,
        description="Observation LunarLander composée de 8 valeurs."
    )


class Prediction(BaseModel):
    """
    Réponse retournée par le service de prédiction.

    Attributes
    ----------
    action : int
        Action choisie par le modèle PPO.

        Valeurs possibles :

        - 0 : ne rien faire ;
        - 1 : propulseur gauche ;
        - 2 : propulseur principal ;
        - 3 : propulseur droit.
    """

    action: int = Field(
        ge=0,
        le=3,
        description="Action prédite par le modèle."
    )


class StepInfo(BaseModel):
    """
    Informations relatives à une étape de simulation.

    Chaque objet représente un instant de la simulation et contient
    l'état observé, l'action choisie ainsi que les récompenses obtenues.

    Attributes
    ----------
    step : int
        Numéro de l'étape.

    observation : list[float]
        Observation de l'environnement.

    action : int
        Action exécutée par l'agent.

    reward : float
        Récompense obtenue pendant cette étape.

    total_reward : float
        Récompense cumulée depuis le début de l'épisode.

    done : bool
        Indique si l'épisode est terminé.
    """

    step: int
    observation: list[float]
    action: int
    reward: float
    total_reward: float
    done: bool


class SimulationResult(BaseModel):
    """
    Résultat complet d'une simulation.

    Ce modèle est utilisé comme réponse principale du service
    de simulation.

    Attributes
    ----------
    total_reward : float
        Récompense totale obtenue pendant l'épisode.

    n_steps : int
        Nombre total d'étapes exécutées.

    success : bool
        Indique si l'atterrissage est considéré comme réussi.

    history : list[StepInfo]
        Historique complet des étapes de la simulation.
    """

    total_reward: float
    n_steps: int
    success: bool
    history: list[StepInfo]