# 🔌 booking-api-tests

[![tests](https://github.com/demid-skachkov/booking-api-tests/actions/workflows/tests.yml/badge.svg)](https://github.com/demid-skachkov/booking-api-tests/actions/workflows/tests.yml)

API tests for [Restful Booker](https://restful-booker.herokuapp.com/apidoc/index.html), a public hotel booking API made for test practice.

**Stack:** Python, pytest, requests, JSON Schema, Postman, Newman, GitHub Actions

## 🔎 What is covered

| Area | Checks |
|---|---|
| 📖 Booking | create, read, search, full and partial update, delete |
| 📐 Contract | required fields, types, date format |
| 🔐 Access | no token and wrong token: status is 403 **and** the data did not change |
| 🐞 Known bugs | [three reported bugs](docs/bug-reports.md), expected to fail until fixed |

## 📮 Postman

Import [the collection](postman/booking-api.postman_collection.json) and run it from top to bottom: it takes a token, then creates, reads, updates and deletes one booking. The same collection runs in CI with Newman.

## 🚀 Run it

~~~bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt

pytest                         # everything
pytest -m smoke                # short run
npx newman run postman/booking-api.postman_collection.json
~~~

## 🧱 Structure

~~~text
api/      client and contract
tests/    tests and fixtures
postman/  collection
docs/     bug reports
~~~

🌱 This is my learning project, I extend it as I learn.
