"""
# Service de monitoring Eagle-1

Ce module centralise les données de monitoring produites après chaque
simulation de l'agent Eagle-1.

## Rôle du module

Le service conserve en mémoire les résultats des simulations afin de fournir
au dashboard Streamlit toutes les informations nécessaires à l'analyse des
performances de l'agent.

Il permet de :

- mémoriser la dernière simulation ;
- conserver un historique des épisodes ;
- transformer l'historique d'une simulation en DataFrame Pandas ;
- calculer des statistiques globales ;
- préparer les données nécessaires aux graphiques du dashboard.

## Données exploitées

Les données manipulées concernent principalement :

- les actions choisies par l'agent ;
- les récompenses obtenues ;
- les observations de l'environnement ;
- la réussite ou l'échec des épisodes ;
- le nombre d'étapes effectuées.

## Classe principale

- `MonitoringService` : stocke les simulations et prépare les données
  destinées au dashboard Streamlit.
"""

import pandas as pd


# =============================================================================
# Constantes
# =============================================================================

# Correspondance entre les actions numériques de LunarLander
# et des libellés lisibles dans le dashboard.
ACTION_LABELS = {
    0: "Nothing",
    1: "Left",
    2: "Main",
    3: "Right"
}


# Noms des huit variables retournées par l'environnement LunarLander.
# Ces colonnes permettent de rendre les observations plus lisibles
# dans les tableaux et les graphiques.
OBSERVATION_COLUMNS = [
    "Position_X",
    "Position_Y",
    "Velocity_X",
    "Velocity_Y",
    "Angle",
    "Angular_Velocity",
    "Left_Leg_Contact",
    "Right_Leg_Contact"
]


# =============================================================================
# Service de monitoring
# =============================================================================

class MonitoringService:
    """
    Service chargé de stocker et préparer les données de monitoring.

    Cette classe conserve les résultats des simulations réalisées par
    l'agent Eagle-1. Elle fournit ensuite plusieurs méthodes permettant
    d'alimenter les endpoints de monitoring du backend.

    Attributes
    ----------
    last_simulation : dict | None
        Dernière simulation complète enregistrée.

    episodes : list
        Historique simplifié des épisodes exécutés.
    """

    def __init__(self):
        """
        Initialise le service de monitoring.

        Au démarrage, aucune simulation n'est encore disponible.
        L'historique des épisodes est donc initialisé avec une liste vide.
        """
        # Dernière simulation complète reçue depuis le service de simulation.
        self.last_simulation = None

        # Historique simplifié des épisodes.
        self.episodes = []

    def save_simulation(self, simulation_result: dict):
        """
        Enregistre une nouvelle simulation.

        La simulation complète est conservée dans `last_simulation`.
        Un résumé plus léger est également ajouté à `episodes` afin de
        calculer les métriques globales du dashboard.

        Parameters
        ----------
        simulation_result : dict
            Résultat complet de la simulation.
            Il contient généralement la récompense totale, le nombre de steps,
            le statut de réussite et l'historique complet.
        """
        try:
            # Vérifie que le résultat reçu est bien exploitable.
            if not isinstance(simulation_result, dict):
                raise ValueError("simulation_result doit être un dictionnaire.")

            # Extraction sécurisée des informations principales.
            total_reward = simulation_result.get("total_reward", 0.0)
            n_steps = simulation_result.get("n_steps", 0)
            success = simulation_result.get("success", False)

            # Sauvegarde de la simulation complète.
            self.last_simulation = simulation_result

            # Ajout d'un résumé de l'épisode à l'historique.
            self.episodes.append({
                "episode_id": len(self.episodes) + 1,
                "total_reward": float(total_reward),
                "n_steps": int(n_steps),
                "success": bool(success)
            })

        except Exception as e:
            # Une erreur de sauvegarde ne doit pas faire planter l'API.
            print(f"Erreur lors de la sauvegarde de la simulation : {e}")

    def _get_history_dataframe(self):
        """
        Construit un DataFrame à partir de l'historique de la dernière simulation.

        Cette méthode transforme l'historique brut de la simulation en un tableau
        Pandas plus simple à exploiter pour les statistiques et visualisations.

        Returns
        -------
        pandas.DataFrame
            DataFrame contenant une ligne par step de simulation.
            Retourne un DataFrame vide si aucune donnée n'est disponible.
        """
        try:
            # Si aucune simulation n'a encore été enregistrée,
            # aucun historique ne peut être construit.
            if self.last_simulation is None:
                return pd.DataFrame()

            # Récupération de l'historique brut.
            history = self.last_simulation.get("history", [])

            # Vérification minimale du format de l'historique.
            if not isinstance(history, list) or len(history) == 0:
                return pd.DataFrame()

            rows = []

            # Parcours de chaque étape de la simulation.
            for item in history:

                # Ignore les éléments mal formatés.
                if not isinstance(item, dict):
                    continue

                # Observation retournée par l'environnement à cette étape.
                obs = item.get("observation", [])

                # Création de la ligne principale du DataFrame.
                row = {
                    "Step": item.get("step", 0),
                    "Action": item.get("action", 0),
                    "Action_Label": ACTION_LABELS.get(item.get("action", 0), "Unknown"),
                    "Reward": item.get("reward", 0.0),
                    "Total_Reward": item.get("total_reward", 0.0),
                    "Done": item.get("done", False),
                }

                # Ajout des variables d'observation si elles sont disponibles.
                if isinstance(obs, (list, tuple)):
                    for col_name, value in zip(OBSERVATION_COLUMNS, obs):
                        row[col_name] = value

                rows.append(row)

            # Conversion finale en DataFrame.
            return pd.DataFrame(rows)

        except Exception as e:
            print(f"Erreur lors de la création du DataFrame historique : {e}")
            return pd.DataFrame()

    def get_summary(self):
        """
        Calcule les statistiques globales des simulations.

        Returns
        -------
        dict
            Résumé contenant :
            - le nombre d'épisodes ;
            - la récompense moyenne ;
            - la meilleure récompense ;
            - le taux de succès ;
            - le nombre moyen de steps.
        """
        try:
            # Si aucun épisode n'est disponible, on retourne un résumé neutre.
            if not self.episodes:
                return {
                    "n_episodes": 0,
                    "mean_reward": 0.0,
                    "best_reward": 0.0,
                    "success_rate": 0.0,
                    "mean_steps": 0.0
                }

            # Conversion de l'historique simplifié en DataFrame.
            df = pd.DataFrame(self.episodes)

            # Calcul des indicateurs globaux.
            return {
                "n_episodes": int(len(df)),
                "mean_reward": float(df["total_reward"].mean()),
                "best_reward": float(df["total_reward"].max()),
                "success_rate": float(df["success"].mean()),
                "mean_steps": float(df["n_steps"].mean())
            }

        except Exception as e:
            print(f"Erreur lors du calcul du résumé : {e}")

            return {
                "n_episodes": 0,
                "mean_reward": 0.0,
                "best_reward": 0.0,
                "success_rate": 0.0,
                "mean_steps": 0.0
            }

    def get_episodes(self):
        """
        Retourne l'historique simplifié des épisodes.

        Returns
        -------
        list
            Liste des épisodes enregistrés avec leurs métriques principales.
        """
        try:
            return self.episodes

        except Exception as e:
            print(f"Erreur lors de la récupération des épisodes : {e}")
            return []

    def get_last_simulation(self):
        """
        Retourne la dernière simulation complète enregistrée.

        Returns
        -------
        dict
            Dernière simulation disponible.
            Si aucune simulation n'existe, retourne une structure vide standard.
        """
        try:
            # Si aucune simulation n'a encore été lancée,
            # on retourne une réponse par défaut.
            if self.last_simulation is None:
                return {
                    "total_reward": 0.0,
                    "n_steps": 0,
                    "success": False,
                    "history": []
                }

            return self.last_simulation

        except Exception as e:
            print(f"Erreur lors de la récupération de la dernière simulation : {e}")

            return {
                "total_reward": 0.0,
                "n_steps": 0,
                "success": False,
                "history": []
            }

    def get_steps(self):
        """
        Retourne toutes les étapes de la dernière simulation.

        Returns
        -------
        list
            Liste de dictionnaires contenant les informations de chaque step.
        """
        try:
            # Construction du DataFrame depuis l'historique.
            df = self._get_history_dataframe()

            if df.empty:
                return []

            # Conversion vers un format JSON-compatible pour l'API.
            return df.to_dict(orient="records")

        except Exception as e:
            print(f"Erreur lors de la récupération des steps : {e}")
            return []

    def get_action_distribution(self):
        """
        Calcule la distribution des actions utilisées par l'agent.

        Returns
        -------
        list
            Liste contenant le nombre d'utilisations de chaque action.
        """
        try:
            df = self._get_history_dataframe()

            # Si aucune donnée n'est disponible, on retourne les quatre actions à zéro.
            if df.empty or "Action_Label" not in df.columns:
                return [
                    {"Action_Label": "Nothing", "Count": 0},
                    {"Action_Label": "Left", "Count": 0},
                    {"Action_Label": "Main", "Count": 0},
                    {"Action_Label": "Right", "Count": 0}
                ]

            # Comptage des actions utilisées pendant la simulation.
            result = (
                df["Action_Label"]
                .value_counts()
                .reindex(["Nothing", "Left", "Main", "Right"], fill_value=0)
                .reset_index()
            )

            # Renommage des colonnes pour correspondre au format attendu par le frontend.
            result.columns = ["Action_Label", "Count"]

            return result.to_dict(orient="records")

        except Exception as e:
            print(f"Erreur lors du calcul de la distribution des actions : {e}")
            return []

    def get_angle_vs_action(self):
        """
        Prépare les données d'analyse entre angle et action.

        Returns
        -------
        list
            Liste contenant le step, l'angle du module et l'action choisie.
        """
        try:
            df = self._get_history_dataframe()

            required_columns = ["Step", "Angle", "Action", "Action_Label"]

            # Vérifie que toutes les colonnes nécessaires sont disponibles.
            if df.empty or not all(col in df.columns for col in required_columns):
                return []

            return df[required_columns].to_dict(orient="records")

        except Exception as e:
            print(f"Erreur lors de la récupération angle/action : {e}")
            return []

    def get_velocity_vs_engine(self):
        """
        Prépare les données d'analyse entre vitesse verticale et moteur utilisé.

        Returns
        -------
        list
            Liste contenant le step, la vitesse verticale et l'action choisie.
        """
        try:
            df = self._get_history_dataframe()

            required_columns = ["Step", "Velocity_Y", "Action", "Action_Label"]

            # Vérifie que les données nécessaires au graphique sont présentes.
            if df.empty or not all(col in df.columns for col in required_columns):
                return []

            return df[required_columns].to_dict(orient="records")

        except Exception as e:
            print(f"Erreur lors de la récupération vitesse/moteur : {e}")
            return []

    def get_reward_curve(self):
        """
        Prépare la courbe de récompense cumulée.

        Returns
        -------
        list
            Liste contenant le step, la récompense instantanée
            et la récompense totale cumulée.
        """
        try:
            df = self._get_history_dataframe()

            required_columns = ["Step", "Reward", "Total_Reward"]

            # Vérifie que les colonnes nécessaires existent.
            if df.empty or not all(col in df.columns for col in required_columns):
                return []

            return df[required_columns].to_dict(orient="records")

        except Exception as e:
            print(f"Erreur lors de la récupération de la courbe de récompense : {e}")
            return []

    def get_variables_table(self):
        """
        Prépare le tableau des variables observées par l'agent.

        Returns
        -------
        list
            Liste contenant les observations de l'environnement pour chaque step.
        """
        try:
            df = self._get_history_dataframe()

            if df.empty:
                return []

            # Colonnes souhaitées pour afficher les observations.
            columns = ["Step"] + OBSERVATION_COLUMNS

            # On conserve uniquement les colonnes réellement présentes.
            existing_columns = [
                col for col in columns if col in df.columns
            ]

            return df[existing_columns].to_dict(orient="records")

        except Exception as e:
            print(f"Erreur lors de la récupération du tableau des variables : {e}")
            return []

    def get_engine_usage_summary(self):
        """
        Calcule un résumé d'utilisation des moteurs.

        Returns
        -------
        dict
            Dictionnaire contenant le nombre d'utilisations de chaque action :
            - nothing ;
            - left ;
            - main ;
            - right.
        """
        try:
            df = self._get_history_dataframe()

            # Si aucune action n'est disponible, on retourne un résumé neutre.
            if df.empty or "Action" not in df.columns:
                return {
                    "nothing": 0,
                    "left": 0,
                    "main": 0,
                    "right": 0
                }

            # Comptage des actions numériques.
            counts = df["Action"].value_counts().to_dict()

            return {
                "nothing": int(counts.get(0, 0)),
                "left": int(counts.get(1, 0)),
                "main": int(counts.get(2, 0)),
                "right": int(counts.get(3, 0))
            }

        except Exception as e:
            print(f"Erreur lors du résumé d'utilisation des moteurs : {e}")

            return {
                "nothing": 0,
                "left": 0,
                "main": 0,
                "right": 0
            }


# =============================================================================
# Instance unique du service
# =============================================================================

# Cette instance est importée par les routes API afin de partager le même état
# de monitoring dans toute l'application backend.
monitoring_service = MonitoringService()