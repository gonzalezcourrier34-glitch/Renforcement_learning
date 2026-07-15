"""
# Service de prédiction Eagle-1

Ce module contient le service chargé de réaliser les prédictions de
l'agent de renforcement Eagle-1.

## Rôle du module

Le service reçoit une observation de l'environnement LunarLander,
la prépare au format attendu par le modèle PPO, puis retourne
l'action prédite.

Le modèle utilisé est chargé une seule fois grâce au module
`load_model`.

## Fonctionnalités

Le service permet de :

- vérifier la validité d'une observation ;
- convertir les données au format NumPy ;
- interroger le modèle PPO ;
- retourner l'action prédite ;
- gérer les erreurs de prédiction sans interrompre l'API.

## Classe principale

- `PredictionService` : réalise les prédictions de l'agent.
"""

import numpy as np

from services.load_model import model_loader


class PredictionService:
    """
    Service chargé de prédire l'action de l'agent.

    Cette classe encapsule les appels au modèle PPO entraîné.
    Elle transforme une observation de l'environnement en une
    action que l'agent doit exécuter.

    Le modèle est récupéré via le chargeur partagé `model_loader`
    afin d'éviter de le recharger à chaque prédiction.
    """

    def predict(self, observation):
        """
        Prédit l'action à partir d'une observation.

        L'observation est convertie au format NumPy attendu par
        Stable Baselines3 avant d'être transmise au modèle PPO.

        Parameters
        ----------
        observation : list | tuple | numpy.ndarray
            Observation courante de l'environnement LunarLander.

        Returns
        -------
        dict
            Dictionnaire contenant :

            - `action` : action prédite par le modèle ;
            - `error` : message d'erreur en cas d'échec.
        """
        try:
            # Vérifie qu'une observation a bien été fournie.
            if observation is None:
                raise ValueError("L'observation est vide.")

            # Conversion de l'observation au format NumPy.
            # Le type float32 correspond au format attendu par PPO.
            obs = np.array(observation, dtype=np.float32)

            # Vérifie que le tableau contient bien des valeurs.
            if obs.size == 0:
                raise ValueError("L'observation est vide.")

            # Récupération du modèle partagé.
            model = model_loader.get_model()

            # Prédiction de l'action.
            # deterministic=True garantit que le modèle choisit toujours
            # l'action la plus probable.
            action, _ = model.predict(
                obs,
                deterministic=True
            )

            # Retour de l'action sous un format compatible JSON.
            return {
                "action": int(action)
            }

        except Exception as e:
            # Une erreur de prédiction est affichée côté serveur
            # mais n'interrompt pas le fonctionnement de l'API.
            print(f"Erreur lors de la prédiction : {e}")

            # Retour d'une action neutre accompagnée du message d'erreur.
            return {
                "action": 0,
                "error": str(e)
            }

    def predict_action(self, observation):
        """
        Retourne directement l'action prédite.

        Cette méthode est un raccourci vers `predict()` lorsqu'il
        n'est pas nécessaire de récupérer les informations de diagnostic.

        Parameters
        ----------
        observation : list | tuple | numpy.ndarray
            Observation courante de l'environnement.

        Returns
        -------
        int
            Action prédite par le modèle PPO.
        """
        # Exécute la prédiction complète.
        result = self.predict(observation)

        # Retourne uniquement l'action.
        return result["action"]


# =============================================================================
# Instance unique du service
# =============================================================================

# Cette instance est partagée par l'ensemble des routes FastAPI afin
# de réutiliser le même service de prédiction.
prediction_service = PredictionService()