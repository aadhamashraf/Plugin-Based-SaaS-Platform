# Plugin-Based SaaS Platform

A modern, scalable SaaS platform built with **FastAPI**, **SQLAlchemy (Async)**, and **Domain-Driven Design (DDD)** principles.

## Features

- **Clean Architecture**: Strict separation of concerns (Domain, Use Cases, Infrastructure, Interfaces).
- **Async First**: Built on `asyncio`, `asyncpg`, and `aiosqlite` for high performance.
- **Plugin System**: extensible architecture allowing dynamic loading of plugins with hooks.
- **Authentication**: JWT-based authentication with Argon2 password hashing.
- **PostgreSQL Ready**: Docker Compose setup for production database.
- **Database Migrations**: Managed via Alembic.
- **Testing**: Comprehensive Pytest suite.

## Project Structure

```
app/
├── domain/         # Pure entities & interfaces
├── use_cases/      # Application business logic
├── infrastructure/ # DB, Repositories, External services
├── interfaces/     # API Routers, CLI
├── core/           # Config, Security, Plugin Base
└── plugins/        # Concrete plugins (e.g., AuditLog)
```

## Getting Started

### Prerequisites

- Python 3.10+
- Docker (optional, for Postgres)

### Installation

1.  Create a virtual environment:
    ```bash
    python -m venv venv
    source venv/bin/activate  # Windows: venv\Scripts\activate
    ```

2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

3.  Apply Migrations:
    ```bash
    alembic upgrade head
    ```

### Running the App

Start the server (uses SQLite by default):

```bash
uvicorn app.main:app --reload
```

Access API documentation at `http://127.0.0.1:8000/docs`.

### Running Tests

```bash
python -m pytest
```

### Production Setup (PostgreSQL)

1.  Start PostgreSQL:
    ```bash
    docker-compose up -d
    ```

2.  Run App with DB connection string:
    ```bash
    set DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost/app
    uvicorn app.main:app
    ```
