# Step 3 — Project Architecture and Folder Structure

## Objective

Establish a modular, maintainable architecture for the Scania APS sensor fault detection MLOps project (`mlops_practise`). This step creates the project skeleton only; implementation comes later.

## 3.1 — Prerequisites

- Step 1: Python environment, uv, Git and GitHub setup completed.
- Step 2: Logging and custom exception handling completed and tested.
- Open the project root in VS Code: `D:\data_science\mlops_practise`.

## 3.2 — Planned architecture

```mermaid
flowchart TD
    A[MongoDB data source] --> B[Data ingestion]
    B --> C[Data validation]
    C --> D[Data transformation]
    D --> E[Model training]
    E --> F[Model evaluation]
    F --> G[Model deployment]
    G --> H[FastAPI prediction service]
    H --> I[Production monitoring]
```

Logging, exception handling, configuration, testing, Docker and CI/CD will support the pipeline. These are planned capabilities, not implemented in this step.

## 3.3 — Directory responsibilities

| Directory | Responsibility |
| --- | --- |
| `src/mlops_practise/components/` | Individual ML pipeline stages |
| `src/mlops_practise/configuration/` | Database connections and application settings |
| `src/mlops_practise/constants/` | Shared constants and default values |
| `src/mlops_practise/entity/` | Configuration and artifact data classes |
| `src/mlops_practise/pipeline/` | Training and prediction workflow orchestration |
| `src/mlops_practise/utils/` | Reusable helper functions |
| `config/` | External configuration and dataset schema files |
| `notebooks/` | EDA and model experiments |
| `scripts/` | Standalone operational scripts |
| `tests/` | Automated unit and integration tests |

For example, the ingestion component will eventually return a `DataIngestionArtifact` containing training and testing file paths. The validation component will consume that artifact. The pipeline coordinates these components rather than implementing their individual responsibilities.

## 3.4 — Create `template.py`

Create `template.py` in the project root, alongside `pyproject.toml`. Do not create it inside `src`.

```python
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent
PACKAGE_DIR = PROJECT_ROOT / "src" / "mlops_practise"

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
        folder_path.mkdir(parents=True, exist_ok=True)

        init_file = folder_path / "__init__.py"
        init_file.touch(exist_ok=True)

        print(f"Package ready: {folder_path.relative_to(PROJECT_ROOT)}")

    for folder in ROOT_FOLDERS:
        folder_path = PROJECT_ROOT / folder
        folder_path.mkdir(parents=True, exist_ok=True)

        gitkeep_file = folder_path / ".gitkeep"
        gitkeep_file.touch(exist_ok=True)

        print(f"Directory ready: {folder_path.relative_to(PROJECT_ROOT)}")


if __name__ == "__main__":
    create_project_structure()
```

### Code explanation

| Code | Purpose |
| --- | --- |
| `from pathlib import Path` | Provides cross-platform path handling. |
| `Path(__file__).resolve().parent` | Locates the project root using the script location, regardless of the current working directory. |
| `PROJECT_ROOT / "src" / "mlops_practise"` | Constructs the package path. |
| `PACKAGE_FOLDERS` | Defines the Python subpackages to create. |
| `ROOT_FOLDERS` | Defines the top-level directories to create. |
| `for folder in ...` | Iterates over the required directory names. |
| `mkdir(parents=True, exist_ok=True)` | Creates missing directories without failing if they already exist. |
| `touch(exist_ok=True)` | Creates a missing file without overwriting existing contents. |
| `__init__.py` | Marks each directory as a regular Python package. |
| `.gitkeep` | Allows Git to track otherwise empty directories; it is a convention, not a Git feature. |
| `relative_to(PROJECT_ROOT)` | Displays shorter, project-relative paths. |
| `if __name__ == "__main__":` | Runs the scaffolding function only when the script is executed directly. |

The script can be rerun without overwriting existing source code. Simple `print()` output is sufficient for this standalone scaffolding utility.

## 3.5 — Execute the script

From the project root, run:

```powershell
uv run python template.py
```

Expected output on Windows:

```text
Package ready: src\mlops_practise\components
Package ready: src\mlops_practise\configuration
Package ready: src\mlops_practise\constants
Package ready: src\mlops_practise\entity
Package ready: src\mlops_practise\pipeline
Package ready: src\mlops_practise\utils
Directory ready: config
Directory ready: notebooks
Directory ready: scripts
Directory ready: tests
```

## 3.6 — Verify the project structure

```text
mlops_practise/
├── config/
│   └── .gitkeep
├── notebooks/
│   └── .gitkeep
├── scripts/
│   └── .gitkeep
├── tests/
│   └── .gitkeep
├── src/
│   └── mlops_practise/
│       ├── __init__.py
│       ├── logger.py
│       ├── exception.py
│       ├── components/
│       │   └── __init__.py
│       ├── configuration/
│       │   └── __init__.py
│       ├── constants/
│       │   └── __init__.py
│       ├── entity/
│       │   └── __init__.py
│       ├── pipeline/
│       │   └── __init__.py
│       └── utils/
│           └── __init__.py
├── .gitattributes
├── .gitignore
├── .python-version
├── LICENSE
├── README.md
├── pyproject.toml
├── template.py
└── uv.lock
```

Local generated directories such as `.venv/`, `logs/` and `__pycache__/` are omitted from this tree and should remain ignored by Git.

## 3.7 — Commit and push to GitHub

Run each command separately:

```powershell
git status
git add .
git diff --cached --stat
git commit -m "chore: establish modular MLOps project architecture"
git push origin main
```

Review the staged files before committing. Do not commit credentials, runtime logs or virtual environments. Verify the new directories on GitHub after pushing.

## Completion checklist

- [ ] Understand the planned pipeline architecture.
- [ ] Understand the responsibility of each directory.
- [ ] Create `template.py`.
- [ ] Execute the scaffolding script successfully.
- [ ] Verify all directories, `__init__.py` and `.gitkeep` files.
- [ ] Review staged changes.
- [ ] Commit and push to GitHub.

## Stop here

Do not install ML dependencies, configure MongoDB or implement pipeline components yet. Proceed to Step 4 only after Step 3 is complete.

**Design note:** This is a chosen modular architecture for our project, not a universal company standard. The scaffolding script anchors paths to the project root and creates `.gitkeep` files automatically to avoid additional manual setup.
