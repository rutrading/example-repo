# example-repo

An example Python project where pushing will run tests in any branch.

## Setup (Windows)

Install uv:
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Close and reopen your terminal after installing.

## Install dependencies

```powershell
uv sync
```

## Run the server

```powershell
uv run uvicorn main:app --reload
```

The API will be available at http://127.0.0.1:8000

## Run tests

```powershell
uv run pytest -v
```

## Endpoints

- GET / - Returns a welcome message
- GET /health - Health check
- GET /add/{a}/{b} - Adds two numbers

## GitHub Actions

Tests run automatically on every push and pull request via GitHub Actions.

Workflow defined in `.github/workflows/test.yml`:

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: astral-sh/setup-uv@v4
      - run: uv run pytest -v
```

How it works:

1. `on: [push, pull_request]` - The workflow triggers on any push to any branch and on pull requests
2. `runs-on: ubuntu-latest` - Runs on a fresh Ubuntu virtual machine provided by GitHub
3. `actions/checkout@v4` - Clones your repository into the runner
4. `astral-sh/setup-uv@v4` - Installs uv on the runner
5. `uv run pytest -v` - uv automatically creates a virtual environment, installs dependencies from pyproject.toml, and runs pytest

Learn more:
- GitHub Actions documentation: https://docs.github.com/en/actions
- Workflow syntax: https://docs.github.com/en/actions/reference/workflow-syntax-for-github-actions
- astral-sh/setup-uv action: https://github.com/astral-sh/setup-uv
- uv documentation: https://docs.astral.sh/uv/
