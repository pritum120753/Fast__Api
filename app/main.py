from fastapi import FastAPI

from app.routers import tickets

api = FastAPI(
    title="FastAPI Ticket Booking API",
    description="A flight ticket booking REST API built with FastAPI and Pydantic.",
    version="1.0.0",
)

api.include_router(tickets.router)


@api.get("/", tags=["meta"], summary="Welcome message")
def index() -> dict[str, str]:
    return {"Message": "Welcome to the Ticket Booking System"}


@api.get("/health", tags=["meta"], summary="Health check")
def health() -> dict[str, str]:
    return {"status": "ok"}


# Conventional alias for `uvicorn app.main:app`
app = api
