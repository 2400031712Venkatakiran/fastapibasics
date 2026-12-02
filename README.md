# FastAPI Basics

A small FastAPI learning project demonstrating path parameters, typed request data, and Pydantic models.

## Overview

This repository contains a minimal API with a greeting endpoint, an endpoint that retrieves an in-memory record by ID, and a POST endpoint that adds a record to an in-memory dictionary.

## Implemented endpoints

| Method | Path | Behaviour |
|---|---|---|
| GET | `/` | Returns a greeting message |
| GET | `/texts/{id}` | Looks up a record by its integer ID |
| POST | `/post_text` | Accepts a `Person` payload and stores it in memory |

The data store is process-local memory; records are not persisted between application restarts.

## Technologies

- Python
- FastAPI
- Pydantic
- Uvicorn

## Project structure

```text
.
├── app.py       # Uvicorn development launcher
├── main.py      # FastAPI application and routes
├── schema.py    # Pydantic request model
└── README.md
```

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install fastapi uvicorn pydantic
```

## Run

Start the API with:

```bash
python app.py
```

The launcher configures Uvicorn on `127.0.0.1:5000`. Open the interactive API documentation at `/docs`.

Alternatively:

```bash
uvicorn main:app --host 127.0.0.1 --port 5000 --reload
```

## Example request

```bash
curl -X POST http://127.0.0.1:5000/post_text \
  -H "Content-Type: application/json" \
  -d '{"name":"Alex","age":21}'
```

## Current limitations

- Records are stored in memory only.
- There is no database integration or authentication.
- The example is intended for learning, not production deployment.

## Possible next steps

- Add request validation and clear error responses for missing IDs.
- Introduce persistent database storage.
- Add automated tests and environment-based configuration.

## Learning outcomes

Practice defining FastAPI routes, path parameters, request-body models, and running an ASGI application.