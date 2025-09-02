### Notes API (FastAPI) ✨

A simple REST API to manage personal notes using FastAPI. Users can register, log in, and create/view notes. Authentication is handled with JWT.

---

### Table of Contents 📚

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
  - [Run the Server](#run-the-server)
- [API Docs](#api-docs)
- [Auth Flow](#auth-flow)
- [Endpoints](#endpoints)
- [Examples](#examples)
- [Contributing](#contributing)
- [License](#license)

---

### Features ✅

- **User registration**: `POST /register`
- **User login (JWT)**: `POST /login`
- **JWT-protected routes**
- **Create note**: `POST /notes`
- **List notes**: `GET /notes`
- **Password hashing** (bcrypt)
- **Interactive API docs** (Swagger / ReDoc)

### Tech Stack 🧰

- **Framework**: FastAPI
- **Server**: Uvicorn
- **Database**: SQLite by default (PostgreSQL compatible)
- **ORM**: SQLAlchemy
- **Auth**: JWT (`python-jose`)
- **Password hashing**: `passlib[bcrypt]`
- **Validation**: Pydantic
- **Forms**: `python-multipart`

### Project Structure 📁

```
notes_api/
│── app/
│   ├── main.py          # FastAPI app entry
│   ├── database.py      # DB connection/session
│   ├── models.py        # SQLAlchemy models
│   ├── schemas.py       # Pydantic schemas
│   ├── crud.py          # DB operations
│   ├── auth.py          # JWT utilities
│   └── routes/
│       ├── notes.py     # Notes endpoints
│       └── users.py     # User endpoints
│── alembic/             # (optional) migrations
│── requirements.txt
│── notes.db             # (created at runtime for SQLite)
```

### Getting Started 🚀

#### Prerequisites 📦

- Python 3.11+

#### Installation 🛠️

```bash
git clone <your-repo-url>
cd notes_api

# Create and activate virtual environment
python -m venv env

# Windows
env\Scripts\activate

# Linux / macOS
# source env/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### Run the Server ▶️

```bash
uvicorn app.main:app --reload
```

Server runs at `http://127.0.0.1:8000`.

### API Docs 📖

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

### Auth Flow 🔐

1. Register a user via `POST /register`.
2. Log in via `POST /login` to receive a JWT access token.
3. In Swagger UI, click "Authorize" and enter `Bearer <your_token>`.
4. Access protected endpoints.

### Endpoints 🔗

- `POST /register` – Create a new user account.
- `POST /login` – Obtain JWT access token.
- `POST /notes` – Create a new note (auth required).
- `GET /notes` – List notes for the current user (auth required).

### Examples 🧪

Register

```bash
curl -X POST http://127.0.0.1:8000/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "user",
    "email": "user@example.com",
    "password": "12345"
  }'
```

Login

```bash
curl -X POST http://127.0.0.1:8000/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=user&password=12345"
```

Create a Note

```bash
curl -X POST http://127.0.0.1:8000/notes \
  -H "Authorization: Bearer <JWT_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "My First Note",
    "content": "This is my note content",
    "tags": "personal"
  }'
```

List Notes

```bash
curl -X GET http://127.0.0.1:8000/notes \
  -H "Authorization: Bearer <JWT_TOKEN>"
```

### Contributing 🤝

Contributions are welcome! Feel free to fork the repo and open a Pull Request.

Potential enhancements:

- Add update/delete note endpoints
- Search/filter notes
- Frontend integration

### License 📄

MIT License
