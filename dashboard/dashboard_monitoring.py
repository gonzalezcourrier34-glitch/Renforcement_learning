"""
# Dashboard Monitoring Eagle-1

Ce module contient l'onglet **Monitoring** de l'application Streamlit.

Il permet d'analyser les résultats des simulations LunarLander réalisées
par l'agent Eagle-1.

## Rôle du module

Ce dashboard affiche :

- un résumé global des performances ;
- la distribution des actions utilisées ;
- l'évolution de la récompense cumulée ;
- les observations reçues par l'agent ;
- l'évolution de l'angle du module ;
- l'évolution de la vitesse verticale.

## Données utilisées

Les données sont récupérées depuis l'API backend via la classe `APIClient`.
Chaque appel API est protégé par un bloc `try / except` afin d'éviter
qu'une erreur côté backend ne fasse planter l'interface Streamlit.

## Fonctions principales

- `safe_dataframe(data)` : convertit une réponse API en DataFrame Pandas.
- `has_columns(df, columns)` : vérifie la présence des colonnes nécessaires.
- `monitoring_tab()` : construit l'interface Streamlit de monitoring.
"""

import pandas as pd
import streamlit as st

from dashboard.api_client import APIClient


# =============================================================================
# Fonctions utilitaires
# =============================================================================

def safe_dataframe(data):
    """
    Convertit une réponse API en DataFrame Pandas.

    Cette fonction sécurise la conversion des données reçues depuis le backend.
    Si les données sont absentes ou mal formatées, elle retourne un DataFrame vide
    au lieu de provoquer une erreur dans l'application.
    """
    try:
        # Si l'API ne retourne aucune donnée, on renvoie un DataFrame vide.
        if data is None:
            return pd.DataFrame()

        # Conversion standard vers un DataFrame Pandas.
        return pd.DataFrame(data)

    except Exception as e:
        # Affichage de l'erreur dans Streamlit sans interrompre le dashboard.
        st.error(f"Erreur lors de la création du DataFrame : {e}")
        return pd.DataFrame()


def has_columns(df, columns):
    """
    Vérifie qu'un DataFrame contient les colonnes attendues.

    Cette fonction est utilisée avant l'affichage des graphiques afin d'éviter
    les erreurs liées à des colonnes absentes.

    """
    return not df.empty and all(col in df.columns for col in columns)


# =============================================================================
# Dashboard principal
# =============================================================================

def monitoring_tab():
    """
    Affiche l'onglet Streamlit dédié au monitoring de l'agent.

    Cette fonction construit l'ensemble de l'écran de monitoring.
    Elle récupère les données depuis l'API, les sécurise, puis les affiche sous
    forme d'indicateurs, de tableaux et de graphiques.

    Sections affichées
    ------------------
    1. Résumé global des performances.
    2. Distribution des actions.
    3. Courbe de récompense cumulée.
    4. Variables observées par l'agent.
    5. Évolution de l'angle du module.
    6. Évolution de la vitesse verticale.
    """
    # Création du client API utilisé pour interroger le backend.
    api = APIClient()

    # =============================================================================
    # 1. Résumé des performances
    # =============================================================================

    try:
        # Récupération du résumé global des simulations.
        summary = api.get_summary()

        # Sécurité : si la réponse n'est pas un dictionnaire, on repart sur un résumé vide.
        if not isinstance(summary, dict):
            summary = {}

        # Création de quatre colonnes pour afficher les métriques principales.
        col1, col2, col3, col4 = st.columns(4)

        # Nombre total d'épisodes simulés.
        col1.metric("Episodes", summary.get("n_episodes", 0))

        # Récompense moyenne obtenue sur les simulations.
        col2.metric("Reward moyenne", round(summary.get("mean_reward", 0.0), 2))

        # Meilleure récompense observée.
        col3.metric("Meilleure reward", round(summary.get("best_reward", 0.0), 2))

        # Pourcentage d'épisodes réussis.
        col4.metric("Succès", f"{summary.get('success_rate', 0.0) * 100:.1f}%")

        st.caption(
            "Ces indicateurs synthétisent les performances obtenues sur l'ensemble "
            "des simulations réalisées."
        )

    except Exception as e:
        # Gestion propre des erreurs lors de la récupération du résumé.
        st.error(f"Erreur lors du chargement du résumé : {e}")

    st.divider()

    # =============================================================================
    # 2. Distribution des actions et évolution de la récompense
    # =============================================================================

    # Création de deux colonnes : actions à gauche, reward à droite.
    col_left, col_right = st.columns(2)

    with col_left:
        st.subheader("Distribution des actions")

        st.caption(
            "Présente la fréquence d'utilisation de chaque propulseur. "
            "Cette visualisation met en évidence la stratégie de pilotage adoptée par l'agent."
        )

        try:
            # Récupération du comptage des actions depuis l'API.
            actions = api.get_actions()

            # Conversion sécurisée en DataFrame.
            actions_df = safe_dataframe(actions)

            # Affichage uniquement si les colonnes nécessaires sont présentes.
            if has_columns(actions_df, ["Action_Label", "Count"]):
                st.bar_chart(
                    actions_df.set_index("Action_Label")["Count"]
                )
            else:
                st.info("Aucune distribution d'action disponible.")

        except Exception as e:
            st.error(f"Erreur lors de l'affichage des actions : {e}")

    with col_right:
        st.subheader("Reward cumulée")

        st.caption(
            "Montre l'évolution de la récompense cumulée au cours de la mission. "
            "Une courbe globalement croissante traduit un comportement performant."
        )

        try:
            # Récupération de la courbe de récompense cumulée.
            reward_curve = api.get_reward_curve()

            # Conversion sécurisée en DataFrame.
            reward_df = safe_dataframe(reward_curve)

            # Affichage de la courbe si les colonnes attendues existent.
            if has_columns(reward_df, ["Step", "Total_Reward"]):
                st.line_chart(
                    reward_df.set_index("Step")["Total_Reward"]
                )
            else:
                st.info("Aucune courbe de reward disponible.")

        except Exception as e:
            st.error(f"Erreur lors de l'affichage de la reward : {e}")

    # =============================================================================
    # 3. Variables observées et analyse de l'orientation
    # =============================================================================

    # Nouvelle ligne de deux colonnes : observations à gauche, angle à droite.
    col_left, col_right = st.columns(2)

    with col_left:
        st.subheader("Features de l'environnement")

        st.caption(
            "Regroupe les observations reçues par l'agent à chaque étape. "
            "Ces variables constituent l'état utilisé pour sélectionner l'action suivante."
        )

        try:
            # Récupération des variables observées par l'agent.
            variables = api.get_variables()

            # Conversion sécurisée en DataFrame.
            variables_df = safe_dataframe(variables)

            # Affichage du tableau si des données sont disponibles.
            if not variables_df.empty:
                st.dataframe(
                    variables_df,
                    width="stretch",
                    height=350
                )
            else:
                st.info("Aucune variable d'environnement disponible.")

        except Exception as e:
            st.error(f"Erreur lors de l'affichage des variables : {e}")

    with col_right:
        st.subheader("Angle selon l'action")

        st.caption(
            "Compare l'angle du module avec les actions choisies. "
            "Ce graphique permet de vérifier si l'agent corrige efficacement son orientation."
        )

        try:
            # Récupération des données angle/action.
            angle = api.get_angle_vs_action()

            # Conversion sécurisée en DataFrame.
            angle_df = safe_dataframe(angle)

            # Affichage du nuage de points si les colonnes nécessaires existent.
            if has_columns(angle_df, ["Step", "Angle"]):
                st.scatter_chart(
                    angle_df,
                    x="Step",
                    y="Angle"
                )
            else:
                st.info("Aucune donnée angle/action disponible.")

        except Exception as e:
            st.error(f"Erreur lors de l'affichage angle/action : {e}")

    # =============================================================================
    # 4. Analyse de la vitesse verticale
    # =============================================================================

    # Dernière ligne de deux colonnes : vitesse verticale à gauche.
    col_left, col_right = st.columns(2)

    with col_left:
        st.subheader("Vitesse verticale")

        st.caption(
            "Suit l'évolution de la vitesse verticale pendant la descente. "
            "Une diminution progressive indique un atterrissage maîtrisé."
        )

        try:
            # Récupération des données de vitesse verticale.
            velocity = api.get_velocity_vs_engine()

            # Conversion sécurisée en DataFrame.
            velocity_df = safe_dataframe(velocity)

            # Affichage de la courbe si les colonnes attendues sont présentes.
            if has_columns(velocity_df, ["Step", "Velocity_Y"]):
                st.line_chart(
                    velocity_df.set_index("Step")["Velocity_Y"]
                )
            else:
                st.info("Aucune donnée de vitesse verticale disponible.")

        except Exception as e:
            st.error(f"Erreur lors de l'affichage de la vitesse verticale : {e}")

    with col_right:
        # Colonne laissée vide pour conserver une mise en page équilibrée.
        st.empty()