# 🐞 Bug reports

Found in [Restful Booker](https://restful-booker.herokuapp.com), a practice API with bugs left in on purpose. Each report is reproduced by a test in [test_known_bugs.py](../tests/test_known_bugs.py).

## BUG-01 Wrong password returns 200 instead of an error

**Severity:** major

**Request:** POST /auth with username admin and password wrong.

**Actual:** status 200, the body says Bad credentials.

**Expected:** status 401. Now a client that checks only the status thinks the login worked.

## BUG-02 Booking without a first name crashes the server

**Severity:** major

**Request:** POST /booking with a valid body, but without firstname.

**Actual:** status 500, Internal Server Error.

**Expected:** status 400 and a message about the missing field.

## BUG-03 Checkout date can be earlier than checkin

**Severity:** critical, wrong data gets into the database

**Request:** POST /booking with checkin 2027-01-15 and checkout 2027-01-10.

**Actual:** status 200, the booking is created.

**Expected:** status 400, the booking is not created.
