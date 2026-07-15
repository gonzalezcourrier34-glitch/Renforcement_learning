"""
# Client API Eagle-1

Ce module centralise les appels HTTP entre le dashboard Streamlit
et le backend FastAPI du projet Eagle-1.

## Rôle du module

La classe `APIClient` permet de :

- lancer une simulation LunarLander ;
- récupérer le résumé des performances ;
- récupérer les données de monitoring ;
- sécuriser les appels `GET` et `POST` ;
- fournir des valeurs par défaut en cas d'erreur API.

## Endpoints utilisés

- `POST /simulation/start`
- `GET /monitoring/summary`
- `GET /monitoring/actions`
- `GET /monitoring/reward-curve`
- `GET /monitoring/variables`
- `GET /monitoring/angle-action`
- `GET /monitoring/velocity-engine`
"""

import requests


class APIClient:
    """
    Client HTTP utilisé pour communiquer avec l'API backend Eagle-1.

    Cette classe masque les détails des appels `requests` afin que les dashboards
    Streamlit puissent appeler des méthodes simples comme `start_simulation()`
    ou `get_summary()`.
    """

    # Adresse du serveur backend.
    # En local, FastAPI tourne généralement sur le port 8000.
    BASE_URL = "http://127.0.0.1:8000"

    def _get(self, endpoint, default=None):
        """
        Effectue une requête HTTP GET vers l'API.
        """
        try:
            # Envoi de la requête GET vers l'endpoint demandé.
            response = requests.get(f"{self.BASE_URL}{endpoint}")

            # Déclenche une erreur si le code HTTP indique un échec.
            response.raise_for_status()

            # Conversion de la réponse JSON en objet Python.
            return response.json()

        except Exception as e:
            # Affichage de l'erreur côté terminal pour faciliter le débogage.
            print(f"Erreur API GET {endpoint} : {e}")

            # Retourne une valeur par défaut pour éviter de faire planter Streamlit.
            return default

    def _post(self, endpoint, default=None):
        """
        Effectue une requête HTTP POST vers l'API.
        """
        try:
            # Envoi de la requête POST vers l'endpoint demandé.
            response = requests.post(f"{self.BASE_URL}{endpoint}")

            # Déclenche une exception si la réponse HTTP n'est pas valide.
            response.raise_for_status()

            # Conversion de la réponse JSON en objet Python.
            return response.json()

        except Exception as e:
            # Affichage de l'erreur côté terminal pour faciliter le diagnostic.
            print(f"Erreur API POST {endpoint} : {e}")

            # Retourne une valeur par défaut pour que l'interface reste stable.
            return default

    def start_simulation(self):
        """
        Lance une nouvelle simulation LunarLander via l'API.
        """
        return self._post("/simulation/start", {})

    def get_summary(self):
        """
        Récupère le résumé global des simulations.
        """
        return self._get("/monitoring/summary", {})

    def get_actions(self):
        """
        Récupère la distribution des actions utilisées par l'agent.
        """
        return self._get("/monitoring/actions", [])

    def get_reward_curve(self):
        """
        Récupère l'évolution de la récompense cumulée.
        """
        return self._get("/monitoring/reward-curve", [])

    def get_variables(self):
        """
        Récupère les variables observées par l'agent.
        """
        return self._get("/monitoring/variables", [])

    def get_angle_vs_action(self):
        """
        Récupère l'évolution de l'angle du module.
        """
        return self._get("/monitoring/angle-action", [])

    def get_velocity_vs_engine(self):
        """
        Récupère l'évolution de la vitesse verticale.
        """
        return self._get("/monitoring/velocity-engine", [])