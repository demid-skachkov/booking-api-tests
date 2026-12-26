import requests

BASE_URL = "https://restful-booker.herokuapp.com"
TIMEOUT = 30


class BookingClient:
    """Thin wrapper over requests: one method per endpoint, no checks inside."""

    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers["Accept"] = "application/json"

    def _send(self, method: str, path: str, token: str | None = None, **kwargs):
        headers = {"Cookie": f"token={token}"} if token else {}
        return self.session.request(
            method, self.base_url + path, headers=headers, timeout=TIMEOUT, **kwargs
        )

    def ping(self):
        return self._send("GET", "/ping")

    def auth(self, username: str, password: str):
        return self._send("POST", "/auth", json={"username": username, "password": password})

    def find(self, **filters):
        return self._send("GET", "/booking", params=filters)

    def get(self, booking_id: int):
        return self._send("GET", f"/booking/{booking_id}")

    def create(self, booking: dict):
        return self._send("POST", "/booking", json=booking)

    def replace(self, booking_id: int, booking: dict, token: str | None = None):
        return self._send("PUT", f"/booking/{booking_id}", token, json=booking)

    def update(self, booking_id: int, fields: dict, token: str | None = None):
        return self._send("PATCH", f"/booking/{booking_id}", token, json=fields)

    def delete(self, booking_id: int, token: str | None = None):
        return self._send("DELETE", f"/booking/{booking_id}", token)
