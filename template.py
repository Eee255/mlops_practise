import logging
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

ROOT_DIR = Path(__file__).resolve().parent

list_of_files = [
    "src/mlops_practise/__init__.py",
    "src/mlops_practise/components/__init__.py",
    "src/mlops_practise/configuration/__init__.py",
    "src/mlops_practise/constants/__init__.py",
    "src/mlops_practise/entity/__init__.py",
    "src/mlops_practise/pipeline/__init__.py",
    "src/mlops_practise/utils/__init__.py",
    "src/mlops_practise/logger.py",
    "src/mlops_practise/exception.py",
    "config/.gitkeep",
    "notebooks/.gitkeep",
    "scripts/.gitkeep",
    "tests/.gitkeep",
    "data/raw/.gitkeep",
    "notebooks/01_data_understanding.ipynb",
    "notes/step4.md",
    ".env",
    ".env.example",
    "src/mlops_practise/configuration/mongodb_connection.py",
    "scripts/upload_data.py",
    "notes/step6.md",
]

for filepath_str in list_of_files:

    filepath = ROOT_DIR / filepath_str

    filepath.parent.mkdir(parents=True, exist_ok=True)

    if not filepath.exists():
        filepath.touch()
        logging.info(f"Created: {filepath}")
    else:
        logging.info(f"Already exists: {filepath}")