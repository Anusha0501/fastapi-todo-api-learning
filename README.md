# Todo API with Full Pydantic Models

A beginner-friendly FastAPI learning project that builds a Todo CRUD API step by step.

## How to Run the Project

### Install dependencies

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Start the API

```bash
uvicorn app.main:app --reload
```

Then open:

- Swagger UI: <http://127.0.0.1:8000/docs>
- ReDoc: <http://127.0.0.1:8000/redoc>
- Health check: <http://127.0.0.1:8000/>

### Run tests

```bash
pytest
```

## Project Structure

```text
app/
  main.py       # FastAPI app, routes, and request flow
  schemas.py    # Pydantic request/response models
  models.py     # SQLAlchemy ORM table models
  database.py   # Database engine, session, and dependency
docs/
  pydantic_examples.py
tests/
  test_todos.py
requirements.txt
README.md
```

## API Study Notes

| Endpoint | Method | Purpose | Success status |
| --- | --- | --- | --- |
| `/` | GET | Check that the API is running | 200 |
| `/todos` | POST | Create a todo | 201 |
| `/todos` | GET | List todos | 200 |
| `/todos/{todo_id}` | GET | Get one todo | 200 |
| `/todos/{todo_id}` | PUT | Update one todo | 200 |
| `/todos/{todo_id}` | DELETE | Delete one todo | 204 |

## Learning Roadmap

1. Read Phase 1 to understand FastAPI, ASGI, Uvicorn, and request flow.
2. Run the app and test the CRUD endpoints in `/docs`.
3. Study `app/schemas.py` to understand Pydantic input and output contracts.
4. Run `python docs/pydantic_examples.py` and intentionally break values to see validation errors.
5. Study `app/models.py` and `app/database.py` to understand how ORM models connect to database tables.
6. Practice the interview questions out loud.

## Production Next Steps

This project is intentionally beginner-friendly. To move toward production, consider adding:

- Alembic migrations instead of `Base.metadata.create_all`.
- PostgreSQL instead of local SQLite.
- Authentication and authorization.
- Pagination and filtering for `GET /todos`.
- Structured logging.
- Environment-based configuration.
- Separate service/repository layers for larger applications.


## Phase 1: FastAPI Foundations

### What are we building?

Before writing the API, we are building a mental model for how a FastAPI application works. This includes FastAPI itself, ASGI, Uvicorn, and the request lifecycle.

### Why do we need it?

If you understand the request flow, debugging becomes much easier. You can tell whether a problem belongs to routing, validation, business logic, database access, or response serialization.

### What is FastAPI?

FastAPI is a modern Python web framework for building APIs. It uses Python type hints to provide request validation, response serialization, dependency injection, and automatic OpenAPI documentation.

Key benefits:

- Fast development because type hints become API contracts.
- Automatic docs at `/docs` and `/redoc`.
- Pydantic-powered validation.
- ASGI support for async workloads.
- Clean dependency injection with `Depends`.

### Why use FastAPI over Flask?

FastAPI and Flask are both useful, but they optimize for different styles.

| Topic | FastAPI | Flask |
| --- | --- | --- |
| Validation | Built in with Pydantic | Usually added with extensions |
| API docs | Automatic OpenAPI docs | Usually added with extensions |
| Async support | ASGI-first | Possible, but historically WSGI-first |
| Type hints | Core design feature | Optional convention |
| Beginner API contracts | Very explicit | More manual |

Use FastAPI when you want strongly typed APIs, automatic docs, and modern async support. Use Flask when you want a very small, flexible framework or are maintaining an existing Flask ecosystem.

### What is ASGI?

ASGI means Asynchronous Server Gateway Interface. It is the standard interface between async Python web servers and Python web applications.

ASGI allows applications to handle:

- HTTP requests.
- WebSockets.
- Long-lived connections.
- Async request processing.

Alternative: WSGI is the older synchronous interface used by frameworks such as traditional Flask and Django deployments.

### What is Uvicorn?

Uvicorn is an ASGI server. It receives network traffic, converts it into ASGI events, sends those events to FastAPI, and sends the response back to the client.

In development, we commonly run:

```bash
uvicorn app.main:app --reload
```

This means: import the `app` object from `app/main.py` and restart automatically when files change.

### How requests flow through FastAPI

1. A client sends an HTTP request.
2. Uvicorn receives the request.
3. Uvicorn passes the request to the FastAPI ASGI app.
4. FastAPI matches the path and HTTP method to a route.
5. FastAPI resolves dependencies declared with `Depends`.
6. Pydantic validates path, query, and body data.
7. The route function runs.
8. FastAPI serializes the return value into JSON.
9. Uvicorn sends the HTTP response back to the client.

### Alternatives

- Flask: simple synchronous web framework with many extensions.
- Django REST Framework: batteries-included API framework on top of Django.
- Starlette: lower-level ASGI toolkit that FastAPI builds on.
- Litestar: another modern typed ASGI framework.

### Interview questions

1. What problem does FastAPI solve?
2. How does FastAPI use Python type hints?
3. What is the difference between ASGI and WSGI?
4. Why is Uvicorn needed if FastAPI is the framework?
5. What happens before a route function is called?

### Common mistakes

- Thinking FastAPI itself is the web server. Uvicorn is the server.
- Skipping type hints and losing FastAPI's best features.
- Confusing async support with automatic performance improvements for CPU-heavy work.
- Returning database ORM objects without understanding response serialization.
- Ignoring the automatic docs, which are useful for learning and testing.

## Phase 2: Build the Todo CRUD API

### What are we building?

We are building four core CRUD features:

- Create Todo with `POST /todos`.
- Get all Todos with `GET /todos`.
- Update Todo with `PUT /todos/{todo_id}`.
- Delete Todo with `DELETE /todos/{todo_id}`.

### Why do we need it?

CRUD is the foundation of most web APIs. Learning CRUD teaches routing, request bodies, path parameters, status codes, validation, and error handling.

### Alternatives

- Use an in-memory dictionary for learning, as this project starts with.
- Use a database for persistence, which we add later with SQLAlchemy.
- Use `PATCH` instead of `PUT` for partial updates. This project uses optional fields, so the update behaves like a beginner-friendly partial update.

### Interview questions

1. What is the difference between `POST`, `GET`, `PUT`, and `DELETE`?
2. Why should create endpoints usually return HTTP 201?
3. Why should delete endpoints often return HTTP 204?
4. How does FastAPI validate a request body?
5. When should an endpoint raise HTTP 404?

### Common mistakes

- Forgetting `response_model`, which makes output contracts unclear.
- Returning 200 for every operation instead of meaningful status codes.
- Not handling missing records.
- Using mutable global storage in production. The dictionary is only for learning.
- Making every update field required when partial updates are desired.

## Phase 3: Pydantic Deep Dive

### What are we building?

We are building explicit Pydantic models for Todo input and output, plus standalone examples that demonstrate validation, defaults, optional fields, and nested models.

### Why do we need it?

APIs receive untrusted input. Pydantic protects your route functions by validating and converting incoming data before your business logic runs.

### `BaseModel`

`BaseModel` is the parent class for Pydantic schemas. When a class inherits from `BaseModel`, Pydantic reads its type hints and creates a validation model.

Example:

```python
class TodoCreate(BaseModel):
    title: str
    completed: bool = False
```

### `Field`

`Field` lets you add validation rules and documentation metadata.

Examples:

```python
title: str = Field(..., min_length=1, max_length=100)
priority: int = Field(default=3, ge=1, le=5)
```

### Validation

Pydantic validates data before the route function receives it. If validation fails, FastAPI returns HTTP 422 with details.

Example invalid body:

```json
{"title": "", "priority": 10}
```

This fails because the title is too short and priority is outside the allowed range.

### Optional fields

Use `str | None` when a field may be null or omitted if it has a default.

```python
description: str | None = None
```

### Default values

Simple immutable defaults can be assigned directly:

```python
completed: bool = False
```

For list or dict defaults, prefer `default_factory`:

```python
tags: list[str] = Field(default_factory=list)
```

### Nested models

Nested models let you validate structured data inside structured data.

```python
class SubTask(BaseModel):
    title: str
    done: bool = False

class TodoWithSubTasks(BaseModel):
    title: str
    subtasks: list[SubTask] = Field(default_factory=list)
```

### Alternatives

- Python dataclasses: useful for internal data structures but not as API-focused.
- Manual validation: flexible but repetitive and easy to get wrong.
- Marshmallow: mature validation/serialization library, common in Flask ecosystems.

### Interview questions

1. What is the role of `BaseModel`?
2. What is the difference between `Optional[str]` and `str | None = None`?
3. Why use `Field(default_factory=list)` instead of `[]`?
4. What happens when request validation fails in FastAPI?
5. Why separate request models from response models?

### Common mistakes

- Using `Optional[str]` but forgetting a default, which can still make the field required.
- Reusing the same schema for create, update, and response when they need different fields.
- Forgetting constraints such as `min_length` for user-facing fields.
- Using mutable defaults carelessly.
- Treating Pydantic models as database tables. Schemas validate data; ORM models map tables.

## Phase 4: SQLAlchemy Models

### What are we building?

We are replacing temporary in-memory storage with a SQLite database and a SQLAlchemy ORM model named `Todo`.

### Why do we need it?

An in-memory dictionary disappears when the server restarts. A database persists data and lets multiple API calls work with the same stored records.

### What is an ORM?

ORM means Object Relational Mapper. It lets Python classes represent database tables and Python objects represent rows.

In this project:

- `Todo` class maps to the `todos` table.
- `Todo.id` maps to the `id` column.
- A `Session` manages database reads and writes.

### Tables

A table stores records of one type. The `todos` table stores todo rows with `id`, `title`, `description`, and `completed` columns.

### Primary keys

A primary key uniquely identifies each row. The `id` column is the primary key for todos.

### Indexes

An index helps the database find rows faster. This project indexes fields commonly used for lookup or filtering, such as `id`, `title`, and `completed`.

### Alternatives

- Raw SQL: maximum control, more repetitive code.
- SQLModel: combines SQLAlchemy and Pydantic patterns, beginner-friendly but another abstraction.
- Django ORM: excellent if you use Django.
- NoSQL databases: useful for document-style data, but less ideal for learning relational basics.

### Interview questions

1. What problem does an ORM solve?
2. What is the difference between a Pydantic schema and a SQLAlchemy model?
3. Why does every table usually need a primary key?
4. What is a database session?
5. When can indexes hurt performance?

### Common mistakes

- Confusing Pydantic models with database models.
- Forgetting to commit after creating, updating, or deleting rows.
- Forgetting to refresh newly created objects before returning generated IDs.
- Creating too many indexes without understanding write overhead.
- Sharing one database session globally across requests.

## Phase 5: 50 FastAPI Interview Questions

1. What is FastAPI?
2. How does FastAPI use Python type hints?
3. What is ASGI?
4. What is Uvicorn?
5. What is the difference between ASGI and WSGI?
6. How do you define a route in FastAPI?
7. What is a path parameter?
8. What is a query parameter?
9. How does FastAPI validate request bodies?
10. What is Pydantic's `BaseModel`?
11. What is the purpose of `Field`?
12. What is the difference between required and optional fields?
13. Why should create and update schemas often be different?
14. What is `response_model` used for?
15. What happens when validation fails?
16. What is HTTP 422?
17. How do you raise a custom HTTP error?
18. What is `HTTPException`?
19. Why use status codes like 201 and 204?
20. What is dependency injection?
21. What does `Depends` do?
22. How can dependencies manage database sessions?
23. What is SQLAlchemy?
24. What is an ORM?
25. What is a database session?
26. What is a primary key?
27. What is an index?
28. What is the difference between SQLite and PostgreSQL?
29. Why should you not use an in-memory dictionary for production data?
30. What does `db.commit()` do?
31. What does `db.refresh()` do?
32. What is the difference between `PUT` and `PATCH`?
33. What is the difference between sync and async route functions?
34. When should you use `async def`?
35. What is OpenAPI?
36. Where can you view FastAPI's Swagger UI docs?
37. What is CORS?
38. How do middleware and dependencies differ?
39. What are tags in FastAPI routes?
40. How do you test FastAPI endpoints?
41. What is `TestClient`?
42. How do you override dependencies in tests?
43. What is serialization?
44. What is deserialization?
45. Why should API responses avoid leaking internal database details?
46. How do environment variables help configure APIs?
47. What is a migration tool such as Alembic used for?
48. How would you paginate a `GET /todos` endpoint?
49. How would you add authentication to FastAPI?
50. How would you deploy a FastAPI application?

### Interview preparation tips

- Explain concepts using the request lifecycle.
- Mention validation, serialization, and OpenAPI whenever discussing Pydantic.
- Separate learning choices from production choices. For example, SQLite is fine for learning, but PostgreSQL is common in production.
- Practice explaining why each HTTP method and status code was chosen.
