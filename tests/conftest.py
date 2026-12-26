import time
import uuid

import pytest
import requests

from api.client import BookingClient


@pytest.fixture(scope="session")
def api() -> BookingClient:
    client = BookingClient()
    # The demo server sleeps when nobody uses it, so give it time to wake up.
    for _ in range(6):
        try:
            if client.ping().ok:
                return client
        except requests.RequestException:
            pass
        time.sleep(10)
    pytest.exit("The demo server does not answer", returncode=1)


@pytest.fixture(scope="session")
def token(api) -> str:
    """Public demo account from the API documentation."""
    return api.auth("admin", "password123").json()["token"]


@pytest.fixture
def new_booking() -> dict:
    """Data for a booking. The last name is unique, so tests do not mix up."""
    return {
        "firstname": "Anna",
        "lastname": f"Test-{uuid.uuid4().hex[:8]}",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {"checkin": "2027-01-10", "checkout": "2027-01-15"},
        "additionalneeds": "Breakfast",
    }


@pytest.fixture
def booking_id(api, token, new_booking):
    """A created booking, deleted after the test."""
    booking_id = api.create(new_booking).json()["bookingid"]
    yield booking_id
    api.delete(booking_id, token)
