from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent
PACKAGE_DIR = ROOT_DIR / "src" / "mlops_practise"

PACKAGE_FOLDERS = [
    "components",
    "configuration",
    "constants",
    "entity",
    "pipeline",
    "utils",
]

ROOT_FOLDERS = [
    "config",
    "notebooks",
    "scripts",
    "tests",
]


def create_project_structure():

    # Create Python package directories
    PACKAGE_DIR.mkdir(parents=True, exist_ok=True)
    (PACKAGE_DIR / "__init__.py").touch(exist_ok=True)

    for folder in PACKAGE_FOLDERS:
        folder_path = PACKAGE_DIR / folder

        folder_path.mkdir(parents=True, exist_ok=True)

        init_file = folder_path / "__init__.py"
        init_file.touch(exist_ok=True)

        print(f"Package created: {folder_path}")

    # Create non-package directories
    for folder in ROOT_FOLDERS:
        folder_path = ROOT_DIR / folder

        folder_path.mkdir(parents=True, exist_ok=True)

        gitkeep_file = folder_path / ".gitkeep"
        gitkeep_file.touch(exist_ok=True)

        print(f"Directory created: {folder_path}")


if __name__ == "__main__":
    create_project_structure()