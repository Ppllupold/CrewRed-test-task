# Travel Planner API

A REST API for managing travel projects and places to visit, built with FastAPI and SQLite.

## Tech Stack

- **FastAPI** — web framework
- **SQLAlchemy 2.x** — ORM
- **Alembic** — database migrations
- **SQLite** — database
- **Pydantic v2** — data validation
- **Requests** — HTTP client for Art Institute API

## Getting Started

### Prerequisites

- Python 3.12+
- Poetry

### Installation

```bash
# Clone the repository
git clone https://github.com/Ppllupold/crew-red-test-task.git
cd crew-red-test-task

# Install dependencies
poetry install

# Activate virtual environment
poetry shell
```

### Environment Variables

Create a `.env` file in the root directory.Use .env.example as template:

### Database Setup

```bash
alembic upgrade head
```

### Run the Application

```bash
uvicorn app.main:app --reload
```

API will be available at `http://localhost:8000`
Swagger docs at `http://localhost:8000/docs`

---

## API Endpoints

### Projects

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/projects` | List all projects |
| GET | `/projects/{id}` | Get a single project |
| POST | `/projects` | Create a project |
| PATCH | `/projects/{id}` | Update a project |
| DELETE | `/projects/{id}` | Delete a project |

### Places

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/projects/{id}/places` | List all places |
| GET | `/projects/{id}/places/{place_id}` | Get a single place |
| POST | `/projects/{id}/places` | Add a place to project |
| PATCH | `/projects/{id}/places/{place_id}` | Update a place |

---

## Example Requests

### Create a project with places

```bash
curl -X POST http://localhost:8000/projects \
  -H "Content-Type: application/json" \
  -d '{
    "name": "My Art Trip",
    "description": "Places I want to visit",
    "start_date": "2026-06-01",
    "places": [
      {"external_id": 27992, "notes": "Famous painting"},
      {"external_id": 28560}
    ]
  }'
```

### Add a place to existing project

```bash
curl -X POST http://localhost:8000/projects/1/places \
  -H "Content-Type: application/json" \
  -d '{"external_id": 5732, "notes": "Must see"}'
```

### Mark a place as visited

```bash
curl -X PATCH http://localhost:8000/projects/1/places/1 \
  -H "Content-Type: application/json" \
  -d '{"is_visited": true}'
```

### Update project info

```bash
curl -X PATCH http://localhost:8000/projects/1 \
  -H "Content-Type: application/json" \
  -d '{"name": "Updated Trip Name"}'
```

---

## Business Rules

- Maximum **10 places** per project
- Places are validated against the **Art Institute of Chicago API** before being added
- A project **cannot be deleted** if any of its places are marked as visited
- When **all places** in a project are marked as visited, the project is automatically marked as completed

---

## Third-party API

This project uses the [Art Institute of Chicago API](https://api.artic.edu/docs/) to validate places.

Example: `https://api.artic.edu/api/v1/artworks/27992`