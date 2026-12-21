Step 1 — Project setup and GitHub setup
Objective: Establish a clean, reproducible development environment with version control before writing any application code.
1.1 — Verify the required tools
Open your Windows PowerShell terminal.

Check Python:
python --version


Check Git:
git --version


Check uv:
uv --version


We will use the following tools:
Tool	Purpose
Python 3.11	Project programming language
Git	Source code version control
GitHub	Remote repository and collaboration
uv	Dependency and virtual environment management
VS Code	Code development
If any of these commands fail, tell me before proceeding.
1.2 — Create a GitHub repository
Go to GitHub — Create new repository.

Enter the following details:
Field	Value
Repository name	sensor-fault-mlops
Description	Production-grade end-to-end MLOps pipeline for sensor fault detection
Visibility	Public
Add README	Yes
Add .gitignore	Python
License	MIT
I am choosing a new repository name so we can build this project independently without affecting your previous projects.

Why are we selecting Python in .gitignore?

Python generates files that should not be uploaded to GitHub, such as virtual environments, cached files and temporary build files. The .gitignore file tells Git which files to exclude.

Public visibility is suitable for your professional portfolio, but we must never commit passwords, API keys or database credentials.

Click Create repository.
1.3 — Clone the repository
Open PowerShell and navigate to the location where you want to build the project.

For example:
G:


Clone your repository:
git clone https://github.com/YOUR_USERNAME/sensor-fault-mlops.git


Replace YOUR_USERNAME with your actual GitHub username.

Navigate into the project:
cd sensor-fault-mlops


Open it in VS Code:
code .


Why clone instead of manually creating a folder?

Cloning automatically connects your local project to the remote GitHub repository and downloads the existing files and Git history.
1.4 — Initialise the Python project using uv
Inside your VS Code terminal, run:
uv init --package --python 3.11


Explanation of the command
Command	Meaning
uv init	Initialises a Python project
--package	Creates an installable Python package with a src layout
--python 3.11	Specifies the Python version
We are using a package-based structure because it provides better separation, maintainability, testing and deployment capabilities than keeping every Python file in the root directory.
1.5 — Create the virtual environment
Run:
uv sync


This command:
- Creates the .venv virtual environment.
- Installs the project and its declared dependencies.
- Creates the uv.lock file.
- Synchronises the environment with pyproject.toml.
Activate the environment:
.venv\Scripts\Activate.ps1


Verify the Python version:
python --version



-------
File	Purpose
__init__.py	Initialises the Python package
pyproject.toml	Project configuration and dependencies
uv.lock	Records exact dependency versions for reproducibility
.python-version	Specifies the project's Python version
.gitignore	Excludes unwanted files from Git
README.md	Project documentation
LICENSE	Defines how others can use the code
Do not create any additional Python files yet.
1.7 — Make your first Git commit
Check the repository status:
git status


Check the remote connection:
git remote -v


Check that the virtual environment is ignored:
git check-ignore .venv/


Stage the project files:
git add .


Create the first development commit:
git commit -m "chore: initialize project structure and Python environment"


Push the changes to GitHub:
git push origin main


Why are we using chore: in the commit message?

Professional engineering teams often follow Conventional Commits:
Prefix	Purpose
chore:	Project setup and maintenance
feat:	New functionality
fix:	Bug fixes
docs:	Documentation changes
test:	Testing changes
refactor:	Code restructuring
ci:	CI/CD changes
We will follow this convention throughout our project.