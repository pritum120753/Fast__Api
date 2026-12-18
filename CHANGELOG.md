# Changelog

## 1.0.0

- Restructured the project into an `app/` package (models, store, routers).
- Proper HTTP status codes: `201` on create, `404` for missing tickets,
  `409` for duplicate ids, `422` for invalid input.
- Added `GET /ticket/{id}` and `GET /health`.
- Cleaned dependencies, added tests, linting (Ruff), CI, and Docker support.
