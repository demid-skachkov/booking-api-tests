"""Nobody can change a booking without a valid token."""
import pytest

pytestmark = pytest.mark.negative


@pytest.mark.parametrize("bad_token", [None, "wrong-token"], ids=["no-token", "wrong-token"])
@pytest.mark.parametrize("action", ["replace", "update", "delete"])
def test_change_is_forbidden(api, new_booking, booking_id, action, bad_token):
    requests_to_try = {
        "replace": lambda: api.replace(booking_id, {**new_booking, "totalprice": 1}, bad_token),
        "update": lambda: api.update(booking_id, {"totalprice": 1}, bad_token),
        "delete": lambda: api.delete(booking_id, bad_token),
    }

    response = requests_to_try[action]()

    assert response.status_code == 403
    # The status alone is not enough: check that the data did not change.
    assert api.get(booking_id).json() == new_booking


def test_unknown_booking_is_not_found(api):
    assert api.get(999_999_999).status_code == 404
