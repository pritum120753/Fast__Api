# FastAPI Ticket Booking API

[![CI](https://github.com/pritum120753/fastapi-ticket-booking-api/actions/workflows/ci.yml/badge.svg)](https://github.com/pritum120753/fastapi-ticket-booking-api/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115%2B-009688)](https://fastapi.tiangolo.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A flight ticket booking REST API built with [FastAPI](https://fastapi.tiangolo.com/)
and Pydantic, with validated input, proper HTTP status codes, automated tests,
linting, CI, and Docker support. Tickets are kept in memory, so this is a
learning/portfolio project rather than a production service.

## Features

- Create, list, read, update, and delete flight tickets
- Input validation with Pydantic (real date/time types)
- Correct status codes: `201` created, `404` not found, `409` duplicate id, `422` invalid input
- Interactive OpenAPI docs at `/docs`
- Tests with pytest, linting with Ruff, CI on Python 3.11-3.13

## Endpoints

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/` | Welcome message |
| `GET` | `/health` | Health check |
| `GET` | `/ticket` | List all tickets |
| `GET` | `/ticket/{id}` | Get one ticket |
| `POST` | `/ticket` | Add a ticket |
| `PUT` | `/ticket/{id}` | Update a ticket |
| `DELETE` | `/ticket/{id}` | Delete a ticket |

Example ticket:

```json
{
  "id": 1,
  "flight_name": "Emirates EK202",
  "flight_date": "2025-10-15",
  "flight_time": "14:30:00",
  "destination": "Dubai"
}
```

```bash
curl -X POST http://127.0.0.1:8000/ticket \
  -H "Content-Type: application/json" \
  -d '{"id":1,"flight_name":"Emirates EK202","flight_date":"2025-10-15","flight_time":"14:30:00","destination":"Dubai"}'
```

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs for the interactive API docs.

## Run with Docker

```bash
docker compose up --build
```

## Tests and linting

```bash
pip install -r requirements-dev.txt
ruff check .
pytest
```

## Project structure

```text
app/
  main.py            # FastAPI app and meta routes
  models.py          # Pydantic models
  store.py           # In-memory ticket store
  routers/tickets.py # Ticket CRUD routes
tests/               # pytest test suite
main.py              # Backward-compatible entry point (uvicorn main:api)
```

## Roadmap

- [ ] Persistent storage with SQLite / SQLModel
- [ ] Search and pagination for tickets
- [ ] Authentication (JWT)
- [ ] Deployed demo

## License

[MIT](LICENSE)
