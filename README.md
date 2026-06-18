# PaymentAPI

A simple Flask-based payment API with Oracle database integration and JWT-protected payment operations.

## Features

- `GET /` health check
- `GET /api/payments/all` retrieve all payments
- `GET /api/payments/spec/<payment_id>` retrieve a payment by ID
- `POST /api/payments` create a payment (JWT required)
- `PUT /api/payments/spec/<payment_id>` update a payment (JWT required)
- `DELETE /api/payments/spec/<payment_id>` delete a payment (JWT required)
- `POST /login` obtain a JWT access token

## Requirements

- Python 3.11+ recommended
- Oracle Database accessible via `oracledb`
- `requirements.txt` lists dependencies such as Flask, Flask-JWT-Extended, and oracledb

## Setup

1. Create a virtual environment:

   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Configure the Oracle connection in `db.py`.
   - Current connection settings:
     - user: `HR`
     - password: `hr`
     - dsn: `ESSNOITREL003:1521/ORCLPDB`

## Run

```bash
python main.py
```

The server starts on `http://0.0.0.0:5000` by default.

## Authentication

Use `POST /login` with JSON payload:

```json
{
  "username": "admin",
  "password": "admin123"
}
```

Successful login returns an `access_token`. Include it in the `Authorization` header for protected routes:

```
Authorization: Bearer <access_token>
```

## Example Requests

Create a payment:

```bash
curl -X POST http://localhost:5000/api/payments \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"customer_id": 1, "amount": 100.0, "currency": "USD", "idempotency_key": "abc123"}'
```

Get a payment by ID:

```bash
curl http://localhost:5000/api/payments/spec/1
```

## Notes

- `GET /api/payments/all` currently uses `cursor.fetchone()` and may need adjustment for multiple rows.
- JWT protection is enabled for `POST`, `PUT`, and `DELETE` payment endpoints.
- For production, do not store `JWT_SECRET_KEY` or database credentials directly in source code.
