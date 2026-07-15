"""
# Dashboard Simulation Eagle-1

Ce module contient l'onglet **Simulation** de l'application Streamlit.

Il permet de visualiser le résultat d'une simulation LunarLander réalisée
par l'agent Eagle-1.

## Rôle du module

Ce dashboard permet de :

- afficher l'animation GIF de la dernière simulation ;
- rejouer progressivement l'historique des actions ;
- afficher les métriques principales de la mission ;
- indiquer si l'atterrissage est réussi ;
- consulter les dernières observations de l'environnement.

## Données utilisées

Les données proviennent de `st.session_state["last_simulation"]`.

Cette variable est alimentée depuis le dashboard principal lorsque
l'utilisateur clique sur le bouton de lancement de simulation.

## Fonctions principales

- `safe_dataframe(data)` : convertit une réponse en DataFrame Pandas.
- `display_success_message(success)` : affiche le résultat final.
- `simulation_tab()` : construit l'interface Streamlit de simulation.
"""

import time
from pathlib import Path

import pandas as pd
import streamlit as st


# =============================================================================
# Constantes d'affichage
# =============================================================================

# Correspondance entre les actions numériques de l'environnement LunarLander
# et des libellés lisibles dans le dashboard.
ACTION_LABELS = {
    0: "Ne rien faire",
    1: "Propulseur gauche",
    2: "Propulseur principal",
    3: "Propulseur droit"
}


# Libellés associés aux huit variables d'observation de l'environnement.
# LunarLander retourne généralement :
# position, vitesse, angle, vitesse angulaire et contacts avec le sol.
OBSERVATION_LABELS = [
    "Position X",
    "Position Y",
    "Vitesse X",
    "Vitesse Y",
    "Angle",
    "Vitesse angulaire",
    "Contact patin gauche",
    "Contact patin droit"
]


# Temps d'attente entre deux lignes pendant le replay du tableau.
# Plus la valeur est faible, plus le replay est rapide.
REPLAY_SPEED = 0.01


# =============================================================================
# Fonctions utilitaires
# =============================================================================

def safe_dataframe(data):
    """
    Convertit des données en DataFrame Pandas de manière sécurisée.

    Cette fonction protège l'interface Streamlit contre les erreurs de format.
    Si les données sont absentes, invalides ou impossibles à convertir,
    un DataFrame vide est retourné.
    """
    try:
        # Si aucune donnée n'est transmise, on retourne un DataFrame vide.
        if data is None:
            return pd.DataFrame()

        # Conversion standard vers un DataFrame Pandas.
        return pd.DataFrame(data)

    except Exception as e:
        # Affiche l'erreur dans Streamlit sans arrêter complètement l'application.
        st.error(f"Erreur DataFrame : {e}")
        return pd.DataFrame()


# =============================================================================
# Affichage du résultat final
# =============================================================================

def display_success_message(success):
    """
    Affiche le résultat final de la mission.

    Si l'atterrissage est réussi, une carte HTML personnalisée et une animation
    Streamlit sont affichées. Sinon, un avertissement indique que la mission
    n'a pas été réussie.

    """
    if success:
        # Message HTML personnalisé pour valoriser une mission réussie.
        st.markdown(
            """
            <div style="
                padding: 20px;
                border-radius: 12px;
                border: 1px solid #22c55e;
                background: linear-gradient(135deg, #052e16, #0f172a);
                color: white;
                margin-top: 15px;
            ">
                <h2>Atterrissage réussi !</h2>
                <p>Mission Eagle-1 accomplie avec succès.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        # Animation native Streamlit affichée uniquement en cas de succès.
        st.balloons()

    else:
        # Message plus sobre si l'agent n'a pas réussi son atterrissage.
        st.warning("Atterrissage non réussi pour cette simulation.")


# =============================================================================
# Dashboard principal
# =============================================================================

def simulation_tab():
    """
    Affiche l'onglet Streamlit dédié à la simulation.

    Cette fonction récupère la dernière simulation stockée dans la session,
    vérifie la validité des données, affiche l'animation de la mission,
    rejoue progressivement l'historique des actions puis présente les métriques
    et les observations finales.

    Sections affichées
    ------------------
    1. Chargement des résultats de simulation.
    2. Visualisation de la mission.
    3. Replay progressif de l'historique.
    4. Résumé des performances.
    5. Dernières observations de l'environnement.
    """

    # =============================================================================
    # 1. Chargement des résultats de la simulation
    # =============================================================================

    # La simulation est lancée depuis le fichier principal.
    # Si aucune simulation n'a encore été exécutée, on affiche un message d'attente.
    if "last_simulation" not in st.session_state:
        st.info("Clique sur **START** pour lancer une simulation.")
        return

    # Récupération de la dernière simulation stockée dans la session Streamlit.
    simulation = st.session_state["last_simulation"]

    # Sécurité : la simulation doit être un dictionnaire.
    if not isinstance(simulation, dict):
        st.error("Données de simulation invalides.")
        return

    # Extraction des informations principales avec valeurs par défaut.
    total_reward = simulation.get("total_reward", 0.0)
    n_steps = simulation.get("n_steps", 0)
    success = simulation.get("success", False)
    history = simulation.get("history", [])

    # Si le backend a retourné une erreur, elle est affichée dans l'interface.
    if "error" in simulation:
        st.warning(f"Erreur retournée par la simulation : {simulation['error']}")

    # Conversion sécurisée de l'historique en DataFrame.
    df = safe_dataframe(history)

    # Sans historique, il n'est pas possible d'afficher le replay.
    if df.empty:
        st.info("Aucun historique disponible pour cette simulation.")
        return

    # Ajout d'une colonne lisible pour les actions.
    if "action" in df.columns:
        df["action_label"] = df["action"].map(ACTION_LABELS).fillna("Action inconnue")
    else:
        df["action_label"] = "Action inconnue"

    # =============================================================================
    # 2. Visualisation de la mission
    # =============================================================================

    # Mise en page en deux colonnes :
    # - à gauche : animation GIF ;
    # - à droite : historique des actions.
    left_col, right_col = st.columns([1.2, 1])

    with left_col:
        animation_placeholder = st.empty()

        st.subheader("Animation du module")
        st.caption(
            "Rejoue l'intégralité de la mission du module lunaire. "
            "Cette animation permet de visualiser le comportement global de l'agent pendant l'atterrissage."
        )

    with right_col:
        table_placeholder = st.empty()

        st.subheader("Historique des actions")
        st.caption(
            "Affiche chronologiquement les décisions prises par l'agent. "
            "Chaque ligne correspond à une étape de la simulation et permet d'analyser la stratégie adoptée."
        )

    # Zone réservée à l'affichage du résultat final après le replay.
    status_placeholder = st.empty()

    # Colonnes que l'on souhaite afficher dans l'historique.
    required_columns = [
        "step",
        "action_label",
        "reward",
        "total_reward",
        "done"
    ]

    # On conserve uniquement les colonnes réellement présentes dans le DataFrame.
    # Cela évite les erreurs si l'API retourne un historique incomplet.
    existing_columns = [
        col for col in required_columns if col in df.columns
    ]

    # Chemin attendu du GIF généré par le backend.
    gif_path = Path.cwd() / "static" / "last_simulation.gif"

    # Affichage du GIF si le fichier existe.
    if gif_path.exists():
        animation_placeholder.image(
            str(gif_path),
            caption="Animation de la simulation"
        )
    else:
        animation_placeholder.warning("GIF introuvable.")

    # =============================================================================
    # 3. Replay progressif de la mission
    # =============================================================================

    # Le replay est exécuté une seule fois par simulation.
    # Le flag évite de relancer l'animation du tableau à chaque rafraîchissement Streamlit.
    if not st.session_state.get("replay_done", False):

        display_rows = []

        if existing_columns:
            # Parcours chronologique de l'historique.
            for _, row in df.iterrows():

                # Insertion en haut pour afficher l'action la plus récente en premier.
                display_rows.insert(0, row)

                # Création d'un DataFrame temporaire contenant les lignes déjà rejouées.
                live_df = pd.DataFrame(display_rows)

                # Mise à jour progressive du tableau.
                table_placeholder.dataframe(
                    live_df[existing_columns],
                    width="stretch",
                    height=450
                )

                # Contrôle la vitesse de remplissage du tableau.
                time.sleep(REPLAY_SPEED)
        else:
            table_placeholder.info("Aucune colonne exploitable dans l'historique.")

        # Mémorise que le replay a été effectué.
        st.session_state["replay_done"] = True

        # Le résultat final est affiché uniquement après le replay.
        with status_placeholder:
            display_success_message(success)

    else:
        # Si le replay a déjà été effectué, on affiche directement le tableau final.
        if existing_columns:
            final_df = df[existing_columns].iloc[::-1]

            table_placeholder.dataframe(
                final_df,
                width="stretch",
                height=450
            )
        else:
            table_placeholder.info("Aucune colonne exploitable dans l'historique.")

    st.divider()

    # =============================================================================
    # 4. Résumé de la mission
    # =============================================================================

    # Affichage des trois indicateurs principaux de la simulation.
    col1, col2, col3 = st.columns(3)

    col1.metric("Récompense totale", f"{float(total_reward):.2f}")
    col2.metric("Nombre de steps", int(n_steps))
    col3.metric("Succès", "Oui" if success else "Non")

    st.caption(
        "Ces indicateurs résument les performances globales de la mission : "
        "récompense obtenue, durée de l'épisode et réussite de l'atterrissage."
    )

    st.divider()

    # =============================================================================
    # 5. Dernières observations de l'environnement
    # =============================================================================

    st.subheader("Dernières observations")

    st.caption(
        "Présente les dernières valeurs observées par l'agent avant la fin de la mission. "
        "Ces variables correspondent à l'état final utilisé par le modèle."
    )

    # Vérifie que l'historique contient bien une colonne d'observations.
    if "observation" not in df.columns:
        st.info("Aucune observation disponible.")
        return

    try:
        # Récupération de la dernière observation de la simulation.
        last_observation = df.iloc[-1]["observation"]

        # Vérification minimale de la structure de l'observation.
        if not isinstance(last_observation, (list, tuple)) or len(last_observation) == 0:
            raise ValueError("Observation vide ou invalide.")

        # Construction d'un tableau lisible avec les noms des variables.
        obs_df = pd.DataFrame(
            {
                "Variable": OBSERVATION_LABELS[:len(last_observation)],
                "Valeur": last_observation
            }
        )

        # Affichage des observations finales.
        st.dataframe(
            obs_df,
            width="stretch"
        )

    except Exception as e:
        # Gestion des erreurs liées au format des observations.
        st.error(f"Erreur lors de l'affichage des observations : {e}")