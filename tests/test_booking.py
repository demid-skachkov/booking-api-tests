import pytest
from jsonschema import validate

from api.schemas import BOOKING


@pytest.mark.smoke
def test_created_booking_can_be_read(api, new_booking, booking_id):
    response = api.get(booking_id)

    assert response.status_code == 200
    assert response.json() == new_booking


def test_booking_matches_contract(api, booking_id):
    validate(api.get(booking_id).json(), BOOKING)


def test_booking_is_found_by_guest_name(api, new_booking, booking_id):
    response = api.find(firstname=new_booking["firstname"], lastname=new_booking["lastname"])

    assert response.json() == [{"bookingid": booking_id}]


def test_replace_changes_all_fields(api, token, new_booking, booking_id):
    changed = {
        **new_booking,
        "firstname": "Maria",
        "totalprice": 300,
        "depositpaid": False,
        "bookingdates": {"checkin": "2027-02-01", "checkout": "2027-02-03"},
    }

    response = api.replace(booking_id, changed, token)

    assert response.status_code == 200
    assert api.get(booking_id).json() == changed


def test_update_changes_only_sent_fields(api, token, new_booking, booking_id):
    response = api.update(booking_id, {"totalprice": 200}, token)

    assert response.status_code == 200
    assert api.get(booking_id).json() == {**new_booking, "totalprice": 200}


def test_deleted_booking_is_gone(api, token, new_booking):
    booking_id = api.create(new_booking).json()["bookingid"]

    assert api.delete(booking_id, token).ok

    assert api.get(booking_id).status_code == 404
