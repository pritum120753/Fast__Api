def test_index(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"Message": "Welcome to the Ticket Booking System"}


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_add_and_get_ticket(client, ticket_data):
    response = client.post("/ticket", json=ticket_data)
    assert response.status_code == 201
    assert response.json() == ticket_data

    response = client.get("/ticket/1")
    assert response.status_code == 200
    assert response.json() == ticket_data

    response = client.get("/ticket")
    assert response.status_code == 200
    assert response.json() == [ticket_data]


def test_add_duplicate_ticket_conflicts(client, ticket_data):
    assert client.post("/ticket", json=ticket_data).status_code == 201
    response = client.post("/ticket", json=ticket_data)
    assert response.status_code == 409


def test_get_missing_ticket_is_404(client):
    assert client.get("/ticket/999").status_code == 404


def test_update_ticket(client, ticket_data):
    client.post("/ticket", json=ticket_data)
    updated = {**ticket_data, "flight_name": "Qatar Airways QR101",
               "flight_date": "2025-10-16", "destination": "London"}
    response = client.put("/ticket/1", json=updated)
    assert response.status_code == 200
    assert response.json() == updated


def test_update_missing_ticket_is_404(client, ticket_data):
    assert client.put("/ticket/999", json=ticket_data).status_code == 404


def test_delete_ticket(client, ticket_data):
    client.post("/ticket", json=ticket_data)
    response = client.delete("/ticket/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1
    assert client.get("/ticket").json() == []
    assert client.delete("/ticket/1").status_code == 404


def test_invalid_ticket_is_422(client, ticket_data):
    bad = {**ticket_data, "flight_date": "not-a-date"}
    assert client.post("/ticket", json=bad).status_code == 422
