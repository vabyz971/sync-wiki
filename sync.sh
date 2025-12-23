# sync.sh

# Chemin vers le répertoire du projet
PROJECT_DIR="$(dirname "$0")"

# Activation de l'environnement virtuel si nécessaire (optionnel)
source "${PROJECT_DIR}/.venv/bin/activate"

# Exécution du script principal
cd "${PROJECT_DIR}" || exit
python main.py
