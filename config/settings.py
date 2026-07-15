from pathlib import Path

# Racine du projet
BASE_DIR = Path(__file__).resolve().parent.parent

# Dossiers
ARTEFACTS_DIR = BASE_DIR / "artefacts"
MODEL_DIR = ARTEFACTS_DIR / "model"

# Modèle
MODEL_PATH = MODEL_DIR / "best_model.zip"

# API
API_TITLE = "API Eagle-1"
API_DESCRIPTION = "API locale permettant d'utiliser le pilote automatique LunarLander"
API_VERSION = "1.0"