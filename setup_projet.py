import json
from pathlib import Path

ROOT = Path("adult-income-analysis")

DIRS = [
    "data/raw",
    "data/processed",
    "src",
    "outputs/figures",
    "outputs/tables",
    "docs",
]

FILES = {
    ".gitignore": (
        "__pycache__/\n*.py[cod]\n.ipynb_checkpoints/\n"
        ".venv/\nvenv/\n.env\n*.log\n.DS_Store\n"
    ),
    "requirements.txt": (
        "numpy\npandas\nscikit-learn\nscipy\nmatplotlib\nseaborn\njupyter\n"
    ),
    "src/__init__.py": '"""Modules du Projet 6 - Revenus des ménages (Adult)."""\n',
    "src/config.py": (
        "RANDOM_STATE = 42\n"
        "CV_FOLDS = 5\n"
        "TARGET_COL = 'income'\n"
    ),
    "src/data_cleaning.py": (
        '"""Étape 1 : Chargement et nettoyage des valeurs manquantes ("?")."""\n'
    ),
    "src/feature_engineering.py": (
        '"""Étape 2 : Regroupement des modalités rares et tranches d\'âge."""\n'
    ),
    "src/stats_tests.py": (
        '"""Étape 3 : Tests du chi-deux et test t / comparaisons."""\n'
    ),
    "src/models_linear_knn.py": (
        '"""Étape 4a : Régression logistique, KNN et baseline majoritaire."""\n'
    ),
    "src/models_trees.py": (
        '"""Étape 4b : Arbre de décision, Forêt aléatoire et importance."""\n'
    ),
    "src/ethics_bias.py": (
        '"""Étape 5 : Analyse des biais, équité et limites."""\n'
    ),
    "README.md": (
        "# Analyse des Revenus des Ménages (Dataset Adult)\n\n"
        "Projet 6 — Groupe 2 (AIA3) | Chef de groupe : Ella Ndzie Joddy Duval\n\n"
        "## Objectif\n"
        "Identifier les facteurs associés à un revenu > 50 000 $ et comparer "
        "les modèles de classification face à la classe majoritaire.\n\n"
        "## Démarrage rapide\n"
        "```bash\n"
        "pip install -r requirements.txt\n"
        "jupyter notebook notebook.ipynb\n"
        "```\n"
    ),
}

def main():
    for d in DIRS:
        folder = ROOT / d
        folder.mkdir(parents=True, exist_ok=True)
        (folder / ".gitkeep").touch(exist_ok=True)

    for rel_path, content in FILES.items():
        file_path = ROOT / rel_path
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_text(content, encoding="utf-8")

    notebook = {
        "cells": [
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": ["# Projet 6 — Revenus des ménages (Adult)\n"],
            }
        ],
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            }
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    (ROOT / "notebook.ipynb").write_text(
        json.dumps(notebook, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(f"Architecture créée dans : {ROOT.resolve()}")

if __name__ == "__main__":
    main()