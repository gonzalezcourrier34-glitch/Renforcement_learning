"""
# Dashboard Streamlit Eagle-1

Ce module définit l'interface principale de l'application Streamlit
du projet **Eagle-1 Mission**.

Il permet de :

- configurer la page Streamlit ;
- afficher une barre latérale de contrôle ;
- lancer une simulation via l'API ;
- stocker le résultat dans `st.session_state` ;
- afficher deux onglets :
    - Simulation ;
    - Monitoring.

## Modules utilisés

- `streamlit` : création de l'interface web.
- `pathlib.Path` : gestion propre des chemins de fichiers.
- `dashboard_simulation` : affichage de l'onglet simulation.
- `dashboard_monitoring` : affichage de l'onglet monitoring.
- `api_client` : communication avec l'API backend.
"""

import streamlit as st
from pathlib import Path

from dashboard_simulation import simulation_tab
from dashboard_monitoring import monitoring_tab
from api_client import APIClient


# Chemin vers le logo de l'application.
# Path(__file__).parent permet de partir du dossier où se trouve ce fichier Python.
LOGO_PATH = Path(__file__).parent / "assets" / "logo2.png"

# Création du client API utilisé pour communiquer avec le backend.
api_client = APIClient()


# Configuration générale de la page Streamlit.
st.set_page_config(
    page_title="Eagle-1 Mission",
    layout="wide"
)


# Ajout de CSS personnalisé pour ajuster l'apparence de l'application.
st.markdown("""
<style>

/* Réduction des marges internes du contenu principal */
.block-container {
    padding-top: 0.5rem;
    padding-bottom: 1rem;
    padding-left: 2rem;
    padding-right: 2rem;
}

/* Largeur fixe de la barre latérale */
section[data-testid="stSidebar"] {
    width: 220px !important;
    min-width: 220px !important;
}

/* Réduction de l'espace en haut de la sidebar */
section[data-testid="stSidebar"] > div {
    padding-top: 0.5rem;
}

/* Réduction de l'espacement vertical entre les blocs Streamlit */
div[data-testid="stVerticalBlock"] {
    gap: 0.5rem;
}

</style>
""", unsafe_allow_html=True)


# Informations générales affichées en haut de la page.
st.caption("Project 11 : Stéphane Gonzalez")
st.title("Eagle-1 La mission vers les étoiles !!!")


# Création des deux onglets principaux de l'application.
tab1, tab2 = st.tabs([
    "Simulation",
    "Monitoring"
])


# Barre latérale de contrôle de la mission.
with st.sidebar:

    # Affichage du logo uniquement si le fichier existe.
    if LOGO_PATH.exists():
        st.image(str(LOGO_PATH), width=160)

    st.header("Contrôle mission")
    st.caption("Lancement de la simulation")

    # Bouton permettant de lancer une simulation.
    if st.button("START", width="stretch"):

        try:
            # Affiche un spinner pendant l'appel API.
            with st.spinner("Simulation en cours..."):
                result = api_client.start_simulation()

            # Vérification minimale du format de réponse attendu.
            if not isinstance(result, dict):
                raise ValueError("Réponse API invalide.")

            # Sauvegarde du résultat dans la session Streamlit.
            # Cela permet aux autres onglets de réutiliser la dernière simulation.
            st.session_state["last_simulation"] = result

            # Indique que le replay n'a pas encore été lancé pour cette simulation.
            st.session_state["replay_done"] = False

        except Exception as e:
            # Affichage d'une erreur lisible dans l'interface.
            st.error(f"Erreur simulation : {e}")


# Affichage du contenu de l'onglet Simulation.
with tab1:
    simulation_tab()


# Affichage du contenu de l'onglet Monitoring.
with tab2:
    monitoring_tab()