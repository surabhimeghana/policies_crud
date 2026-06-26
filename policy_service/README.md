# Policy Lookup Service

A FastAPI CRUD application for managing insurance policies.

## Technologies Used

- FastAPI
- SQLAlchemy
- SQLite
- Pytest

## Run the Application

```bash
python -m uvicorn app.main:app --reload
```

## API Endpoints

GET /health

GET /policies

GET /policies/{policy_id}

POST /policies

PUT /policies/{policy_id}

PATCH /policies/{policy_id}

DELETE /policies/{policy_id}