# FastAPI Ticket Booking API

A small flight ticket booking REST API built with [FastAPI](https://fastapi.tiangolo.com/) and Pydantic. Tickets are kept in memory, so this is a learning/practice project rather than a production service.

## Endpoints

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/` | Welcome message |
| `GET` | `/ticket` | List all tickets |
| `POST` | `/ticket` | Add a ticket |
| `PUT` | `/ticket/{ticket_id}` | Update a ticket |
| `DELETE` | `/ticket/{ticket_id}` | Delete a ticket |

A ticket has `id`, `flight_name`, `flight_date`, `flight_time`, and `destination`.

## Run locally

```bash
pip install -r requirements.txt
uvicorn main:api --reload
```

Then open http://127.0.0.1:8000/docs for the interactive API docs.

## Tests

```bash
pytest
```

Tests in `test_main.py` cover listing, adding, updating, and deleting tickets using FastAPI's `TestClient`.
