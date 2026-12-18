from app.models import Ticket


class TicketStore:
    """In-memory ticket storage.

    Kept behind a small class so it can later be swapped for a real
    database (SQLite/SQLModel) without changing the routes.
    """

    def __init__(self) -> None:
        self._tickets: dict[int, Ticket] = {}

    def list(self) -> list[Ticket]:
        return list(self._tickets.values())

    def get(self, ticket_id: int) -> Ticket | None:
        return self._tickets.get(ticket_id)

    def add(self, ticket: Ticket) -> bool:
        """Add a ticket. Returns False if the id already exists."""
        if ticket.id in self._tickets:
            return False
        self._tickets[ticket.id] = ticket
        return True

    def update(self, ticket_id: int, ticket: Ticket) -> Ticket | None:
        if ticket_id not in self._tickets:
            return None
        updated = ticket.model_copy(update={"id": ticket_id})
        self._tickets[ticket_id] = updated
        return updated

    def delete(self, ticket_id: int) -> Ticket | None:
        return self._tickets.pop(ticket_id, None)

    def clear(self) -> None:
        self._tickets.clear()


store = TicketStore()
