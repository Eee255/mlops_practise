from pathlib import Path


PACKAGE_DIR = Path("src") / "mlops_practise"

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

    for folder in PACKAGE_FOLDERS:
        folder_path = PACKAGE_DIR / folder

        folder_path.mkdir(
            parents=True,
            exist_ok=True
        )

        init_file = folder_path / "__init__.py"

        init_file.touch(exist_ok=True)

        print(f"Package created: {folder_path}")

    for folder in ROOT_FOLDERS:
        folder_path = Path(folder)

        folder_path.mkdir(
            parents=True,
            exist_ok=True
        )

        print(f"Directory created: {folder_path}")


if __name__ == "__main__":
    create_project_structure()