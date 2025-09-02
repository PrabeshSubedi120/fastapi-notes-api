Notes API - FastAPI Project
Project Overview

This is a REST API for a Notes application built with FastAPI.
Users can register, log in, and manage their personal notes. Authentication is handled using JWT tokens.

Features

User registration (/register)

User login with JWT token (/login)

JWT authentication for secure endpoints

Create notes (/notes POST)

View notes (/notes GET)

Password hashing for security

Interactive API docs with Swagger UI

Tech Stack

Backend: FastAPI

Server: Uvicorn

Database: SQLite (or PostgreSQL)

ORM: SQLAlchemy

Authentication: JWT (python-jose)

Password Hashing: passlib[bcrypt]

Data Validation: Pydantic

Form handling: python-multipart

Project Structure
notes_api/
│── app/
│ ├── main.py # Entry point
│ ├── database.py # DB connection
│ ├── models.py # SQLAlchemy models
│ ├── schemas.py # Pydantic models
│ ├── crud.py # DB logic
│ ├── auth.py # JWT authentication
│ ├── routes/
│ │ ├── notes.py # Notes endpoints
│ │ └── users.py # User endpoints
│── alembic/ # DB migrations
│── requirements.txt
│── .gitignore

Installation

Clone the repository:

git clone <your-repo-url>
cd notes_api

Create a virtual environment:

python -m venv env

Activate the virtual environment:

Windows:

env\Scripts\activate

Linux / Mac:

source env/bin/activate

Install dependencies:

pip install -r requirements.txt

Running the Server
uvicorn app.main:app --reload

Server will run at: http://127.0.0.1:8000

API Documentation

Swagger UI: http://127.0.0.1:8000/docs

ReDoc UI: http://127.0.0.1:8000/redoc

Usage
Register a new user

Endpoint: POST /register

Example body:

{
"username": "user",
"email": "user@example.com",
"password": "12345"
}

Login

Endpoint: POST /login

Example body:

username: user
password: 12345

Response: JWT token for authorization.

Authorize in Swagger

Click Authorize (top-right in Swagger UI)

Enter your username & password

Close → now you can access protected endpoints

Create a note

Endpoint: POST /notes

Example body:

{
"title": "My First Note",
"content": "This is my note content",
"tags": "personal"
}

View notes

Endpoint: GET /notes

Response: List of all notes for the logged-in user

Contributing

Feel free to fork, star, and submit pull requests.

Add update/delete endpoints for notes

Add search/filter functionality

Integrate a frontend app

License

This project is licensed under MIT License.
