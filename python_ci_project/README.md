# Python CI Demo

A small calculator project demonstrating unit tests, linting with Ruff, and
continuous integration with GitHub Actions.

## Project structure

```text
python_ci_project/
├── .github/
│   └── workflows/
│       └── python-ci.yml
├── src/
│   └── calculator/
│       ├── __init__.py
│       └── operations.py
├── tests/
│   └── test_operations.py
├── pyproject.toml
└── README.md
```

## Run locally

Python 3.9 or newer is required.

```bash
python -m venv .venv
```

Activate the environment:

- macOS/Linux: `source .venv/bin/activate`
- Windows PowerShell: `.venv\Scripts\Activate.ps1`

Install the package and development dependencies:

```bash
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

Run linting and tests:

```bash
ruff check .
pytest -v
```

## GitHub Actions

The workflow at `.github/workflows/python-ci.yml` runs on every push and
every pull request. It checks out the repository, installs Python and the
project dependencies, runs Ruff lint checks, and executes the unit tests.

## Expected result

All five tests should pass, and Ruff should report no lint errors.
