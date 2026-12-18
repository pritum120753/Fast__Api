# Contributing

Thanks for your interest in improving this project.

## Local setup

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload
```

## Before opening a pull request

```bash
ruff check .
pytest
```

- Keep changes small and focused.
- Add or update tests for behaviour changes.
- Use clear commit messages, e.g. `feat: add ticket search`, `fix: return 404 for missing ticket`.
