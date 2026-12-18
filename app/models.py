from datetime import date, time

from pydantic import BaseModel, Field


class Ticket(BaseModel):
    """A flight ticket."""

    id: int = Field(..., gt=0, examples=[1])
    flight_name: str = Field(..., min_length=1, examples=["Emirates EK202"])
    flight_date: date = Field(..., examples=["2025-10-15"])
    flight_time: time = Field(..., examples=["14:30:00"])
    destination: str = Field(..., min_length=1, examples=["Dubai"])
