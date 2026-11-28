from fastapi.testclient import TestClient
import pytest

from src.app import activities, app


client = TestClient(app)


@pytest.fixture
def soccer_participants():
    participants = activities["Soccer Team"]["participants"]
    original_participants = participants.copy()
    yield participants
    participants[:] = original_participants


def test_update_participant_email(soccer_participants):
    activity = "Soccer Team"
    original_email = "student@mergington.edu"
    updated_email = "updated@mergington.edu"
    soccer_participants[:] = [original_email]

    response = client.patch(
        f"/activities/{activity}/participants/{original_email}",
        params={"new_email": updated_email},
    )

    assert response.status_code == 200
    assert soccer_participants == [updated_email]


def test_update_participant_rejects_duplicate_email(soccer_participants):
    activity = "Soccer Team"
    first_email = "first@mergington.edu"
    existing_email = "existing@mergington.edu"
    soccer_participants[:] = [first_email, existing_email]

    response = client.patch(
        f"/activities/{activity}/participants/{first_email}",
        params={"new_email": existing_email},
    )

    assert response.status_code == 400
    assert soccer_participants == [first_email, existing_email]
