from fastapi import APIRouter, HTTPException, status

from app.models import Ticket
from app.store import store

router = APIRouter(prefix="/ticket", tags=["tickets"])


@router.get("", response_model=list[Ticket], summary="List all tickets")
def get_tickets() -> list[Ticket]:
    return store.list()


@router.get("/{ticket_id}", response_model=Ticket, summary="Get one ticket")
def get_ticket(ticket_id: int) -> Ticket:
    ticket = store.get(ticket_id)
    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return ticket


@router.post(
    "",
    response_model=Ticket,
    status_code=status.HTTP_201_CREATED,
    summary="Add a ticket",
)
def add_ticket(ticket: Ticket) -> Ticket:
    if not store.add(ticket):
        raise HTTPException(
            status_code=409, detail=f"Ticket with id {ticket.id} already exists"
        )
    return ticket


@router.put("/{ticket_id}", response_model=Ticket, summary="Update a ticket")
def update_ticket(ticket_id: int, ticket: Ticket) -> Ticket:
    updated = store.update(ticket_id, ticket)
    if updated is None:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return updated


@router.delete("/{ticket_id}", response_model=Ticket, summary="Delete a ticket")
def delete_ticket(ticket_id: int) -> Ticket:
    deleted = store.delete(ticket_id)
    if deleted is None:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return deleted
