"""Bugs from docs/bug-reports.md, reproduced by tests.

strict=True: when a bug is fixed, the test turns red and reminds to close the report.
"""
import pytest

pytestmark = pytest.mark.known_bug


@pytest.mark.xfail(reason="BUG-01", strict=True, raises=AssertionError)
def test_wrong_password_returns_401(api):
    response = api.auth("admin", "wrong")

    assert response.status_code == 401, response.text


@pytest.mark.xfail(reason="BUG-02", strict=True, raises=AssertionError)
def test_missing_field_returns_400(api, new_booking):
    del new_booking["firstname"]

    response = api.create(new_booking)

    assert response.status_code == 400, response.text


@pytest.mark.xfail(reason="BUG-03", strict=True, raises=AssertionError)
def test_checkout_before_checkin_is_refused(api, token, new_booking):
    new_booking["bookingdates"] = {"checkin": "2027-01-15", "checkout": "2027-01-10"}

    response = api.create(new_booking)
    if response.ok:
        api.delete(response.json()["bookingid"], token)

    assert response.status_code == 400, response.text
