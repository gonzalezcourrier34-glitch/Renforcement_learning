"""
# Chargement du modèle Eagle-1

Ce module est responsable du chargement du modèle d'apprentissage
par renforcement utilisé par l'application.

## Rôle du module

Le modèle PPO est chargé une seule fois au démarrage de l'application,
puis partagé entre les différents services du backend.

Cette approche évite de recharger le fichier à chaque simulation,
ce qui réduit considérablement le temps de réponse de l'API.

## Modèle utilisé

Le modèle est un agent entraîné avec l'algorithme **PPO**
(Proximal Policy Optimization) de Stable Baselines3.

Le chemin vers le modèle est défini dans le fichier
`config.settings`.
"""

from stable_baselines3 import PPO

from config.settings import MODEL_PATH


class ModelLoader:
    """
    Charge et met à disposition le modèle PPO.

    Cette classe encapsule le chargement du modèle entraîné.
    Le modèle est chargé une seule fois lors de la création de
    l'objet puis peut être récupéré par les différents services
    via la méthode `get_model()`.
    """

    def __init__(self):
        """
        Charge le modèle PPO depuis son fichier.

        Le chemin du modèle est défini dans `config.settings`.
        Le chargement est effectué une seule fois au démarrage
        de l'application.
        """
        # Chargement du modèle entraîné.
        self.model = PPO.load(MODEL_PATH)

    def get_model(self):
        """
        Retourne le modèle PPO chargé.
        """
        return self.model


# =============================================================================
# Instance unique utilisée dans toute l'application
# =============================================================================

# Le modèle est chargé une seule fois puis partagé par l'ensemble
# des services du backend afin d'éviter plusieurs chargements du
# même fichier sur le disque.
model_loader = ModelLoader()