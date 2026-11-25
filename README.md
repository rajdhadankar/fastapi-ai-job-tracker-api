<div align="center">

# Job Tracker API

**A modern, asynchronous backend API for tracking job applications — built with FastAPI, Python 3.14, PostgreSQL 18, Async SQLAlchemy 2.0, and Docker.**

[![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-18-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy_2.0-Async-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)](https://www.sqlalchemy.org/)
[![Alembic](https://img.shields.io/badge/Alembic-Migrations-2C3E50?style=for-the-badge)](https://alembic.sqlalchemy.org/)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)
[![uv](https://img.shields.io/badge/uv-Package_Manager-DE5FE9?style=for-the-badge&logo=astral&logoColor=white)](https://docs.astral.sh/uv/)

</div>

---

## Overview

**Job Tracker API** is a production-structured, high-concurrency REST API designed to manage and track job applications cleanly and securely. Built from the ground up with modern Python 3.14 features, full asynchronous database I/O, environment-driven configuration, and containerized PostgreSQL, it follows clean architecture practices for scalability and maintainability.

---

## Key Highlights & Architecture

- **Fully Asynchronous Data Layer:** Uses SQLAlchemy 2.0 (`create_async_engine`, `async_sessionmaker`) paired with the high-performance `asyncpg` PostgreSQL driver for non-blocking database operations.
- **Modern Python 3.14 & `uv` Workflow:** Lightning-fast dependency resolution, deterministic lockfiles (`uv.lock`), and native `uuid.uuid7` time-ordered primary keys for optimal PostgreSQL B-tree indexing.
- **Type-Safe Configuration:** Environment variables are validated at startup via `pydantic-settings`, dynamically constructing safe SQLAlchemy connection URLs without exposing raw credentials.
- **Clean Dependency Injection:** Uses FastAPI's `Depends` with `typing.Annotated` and an async generator (`get_db`) to guarantee automatic session lifecycle management per request.
- **Containerized PostgreSQL 18:** Isolated database environment managed with Docker Compose, persistent named volumes (`pgdata`), and `.env`-backed configuration.
- **Async Schema Migrations:** Configured with Alembic's async template, automatically discovering ORM models via centralized `Base.metadata`.

---

## Tech Stack

| Layer | Technology | Purpose |
| :--- | :--- | :--- |
| **Runtime** | Python 3.14 | Core language runtime with native `uuid.uuid7` support |
| **Web Framework** | FastAPI + Uvicorn | High-performance ASGI web framework & interactive OpenAPI docs |
| **Package Manager** | `uv` | Fast virtual environment & dependency management |
| **Database** | PostgreSQL 18 (`postgres:18-trixie`) | Relational database running in Docker |
| **ORM & Driver** | SQLAlchemy 2.0 (`asyncio`) + `asyncpg` | Asynchronous ORM, connection pooling, and PostgreSQL driver |
| **Migrations** | Alembic (Async) | Version-controlled database schema migrations |
| **Validation & Config** | Pydantic v2 & `pydantic-settings` | Request/response validation and `.env` configuration loading |
| **Containerization** | Docker & Docker Compose | Reproducible local database infrastructure |

---

## Project Structure

```text
Job_Tracker_API/
├── compose.yaml                  # Docker Compose setup for PostgreSQL 18
├── README.md                     # Project documentation
└── backend/
    ├── alembic/                  # Async Alembic migration environment
    │   ├── versions/             # Auto-generated schema migration scripts
    │   └── env.py                # Dynamic async DB URL & Base.metadata wiring
    ├── app/
    │   ├── core/
    │   │   ├── __init__.py
    │   │   └── config.py         # Pydantic BaseSettings & dynamic database_url
    │   ├── db/
    │   │   ├── __init__.py
    │   │   ├── base.py           # SQLAlchemy 2.0 DeclarativeBase
    │   │   └── session.py        # Async engine, SessionLocal & get_db dependency
    │   ├── models/
    │   │   ├── __init__.py       # Central ORM model registry for Alembic
    │   │   └── user.py           # User model (UUIDv7 PK, indexed email, TZ timestamps)
    │   ├── __init__.py
    │   └── main.py               # FastAPI app entrypoint & API routes
    ├── alembic.ini               # Alembic configuration
    ├── .env                      # Environment secrets (gitignored, create locally)
    ├── .gitignore                # Excludes .env, .venv, and cache artifacts
    ├── .python-version           # Pins Python 3.14
    ├── pyproject.toml            # Dependencies & FastAPI CLI entrypoint
    └── uv.lock                   # Locked dependency versions
```

---

## Prerequisites

Make sure the following tools are installed on your machine before getting started:

- [**Python 3.14+**](https://www.python.org/downloads/)
- [**`uv`**](https://docs.astral.sh/uv/getting-started/installation/) (Astral Python package manager)
- [**Docker Desktop**](https://www.docker.com/products/docker-desktop/) (with WSL 2 enabled on Windows)
- [**Git**](https://git-scm.com/)

---

## Getting Started

### 1. Clone the Repository

```bash
git clone [https://github.com/rajdhadankar/fastapi-ai-job-tracker-api.git](https://github.com/rajdhadankar/fastapi-ai-job-tracker-api.git)
cd fastapi-ai-job-tracker-api
```

### 2. Configure Environment Variables

Create a `.env` file inside the `backend/` directory (`backend/.env`):

```env
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your_secure_password
POSTGRES_DB=job_tracker_api_db
POSTGRES_HOST=localhost
POSTGRES_PORT=5433
```

> **Note:** Host port `5433` is mapped to container port `5432` to prevent port conflicts with any locally installed PostgreSQL service. Both Docker Compose (`compose.yaml`) and FastAPI (`app/core/config.py`) read from `backend/.env`.

### 3. Start PostgreSQL with Docker Compose

From the project root directory (where `compose.yaml` is located):

```bash
docker compose up -d
docker compose ps
```

Verify that the PostgreSQL container is running and mapped to `127.0.0.1:5433->5432/tcp`.

### 4. Install Python Dependencies

Navigate into the `backend/` directory and sync the virtual environment using `uv`:

```bash
cd backend
uv sync
```

### 5. Verify Database & Alembic Connection

Confirm that Alembic connects cleanly to the running PostgreSQL container:

```bash
uv run alembic current
```

### 6. Run the Development Server

Start FastAPI with hot-reload enabled:

```bash
uv run fastapi dev
```

Once running, access the API and interactive documentation at:

- **Base URL:** `http://127.0.0.1:8000`
- **Swagger UI:** `http://127.0.0.1:8000/docs`
- **ReDoc:** `http://127.0.0.1:8000/redoc`

---

## API Endpoints

| Method | Endpoint | Description | Sample Response |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Root welcome endpoint | `{"message": "Welcome to Job Tracker API"}` |
| `GET` | `/health` | Verifies API and live PostgreSQL connectivity (`SELECT 1`) | `{"status": "ok", "database": "ok"}` |

---

## Database Schema & Migrations

### Current Models

- **`users` (`app/models/user.py`):**
  - `id` — `UUID` (Primary Key, default `uuid.uuid7`)
  - `email` — `VARCHAR(255)` (Unique, Indexed)
  - `hashed_password` — `VARCHAR(255)`
  - `full_name` — `VARCHAR(200)`
  - `created_at` — `TIMESTAMPTZ` (Database-level `server_default=func.now()`)

### Common Alembic & Docker Commands

Run Alembic commands from inside `backend/`:

```bash
# Check current migration revision
uv run alembic current

# Generate a new migration after updating ORM models
uv run alembic revision --autogenerate -m "create users table"

# Apply all pending migrations
uv run alembic upgrade head
```

Run Docker/PostgreSQL inspection commands from the project root:

```bash
# Open an interactive psql shell inside the PostgreSQL container
docker compose exec db psql -U postgres -d job_tracker_api_db

# Stop the container (keeps database data safe in the pgdata volume)
docker compose down
```

---

## Project Roadmap

- [x] Project scaffolding with `uv`, Python 3.14, and FastAPI
- [x] Containerized PostgreSQL 18 setup with Docker Compose & persistent volume
- [x] Environment-driven configuration with `pydantic-settings`
- [x] Async SQLAlchemy 2.0 engine, `get_db` dependency, and live `/health` DB ping
- [x] `DeclarativeBase`, `User` ORM model with `uuid.uuid7`, and Async Alembic setup
- [ ] Generate and apply initial Alembic migration for the `users` table
- [ ] User registration, password hashing, and JWT authentication
- [ ] Job application CRUD endpoints with filtering and status tracking
- [ ] AI-powered job tracking & resume analysis integration

---

## Author

**Raj Dhadankar**
- GitHub: [@rajdhadankar](https://github.com/rajdhadankar)