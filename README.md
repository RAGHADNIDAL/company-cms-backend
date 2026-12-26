# Company CMS: Backend

The API for the Ebtikar AI company website and its admin dashboard.
Built with **FastAPI**, **PostgreSQL**, **SQLAlchemy** and **Alembic**.

The frontend is in a separate repository: `company-cms-frontend`.

## Features

- Public API for the website: content, services and the contact form
- Login with **JWT** access tokens (30 minutes)
- Passwords saved as **Argon2** hashes, never as plain text
- Two roles: **user** and **admin**. FastAPI checks the role on every admin request, not only the frontend
- No public sign up: the admin **invites** people by email, and they set their own password from a one-time link (valid for 48 hours)
- Admins can manage services, website content, contact messages and user accounts (activate or deactivate, never delete)

## Requirements

- Python 3.12 or newer
- PostgreSQL

## Setup

**1. Create a virtual environment and install the packages**

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

**2. Create the database**

Create an empty PostgreSQL database called `company_cms` (for example from pgAdmin).

**3. Add your settings**

Copy `.env.example` to a new file called `.env` and fill in your own values.
The file explains each setting. Never commit `.env`.

**4. Create the tables**

```bash
alembic upgrade head
```

**5. Create the first admin**

```bash
python create_admin.py
```

It asks for an email, a name and a password. If the email already belongs to a user, that user becomes an admin.

**6. Run the server**

```bash
uvicorn main:app --reload
```

- API: http://localhost:8000
- Interactive docs (Swagger): http://localhost:8000/docs

## Invite emails

- If `SMTP_HOST` is empty in `.env`, the invite link is **printed in the terminal**. This is enough for local testing.
- To send real emails with Gmail, turn on 2-Step Verification, create an **App Password**, and fill in the `SMTP_*` settings in `.env`.

## API overview

| Method | Path | Who |
|---|---|---|
| GET | `/content` | Everyone |
| PUT | `/content` | Admin |
| GET | `/services`, `/services/{id}` | Everyone |
| POST, PUT, DELETE | `/services`, `/services/{id}` | Admin |
| POST | `/messages` | Everyone |
| GET, DELETE | `/messages`, `/messages/{id}` | Admin |
| POST | `/auth/login` | Everyone |
| POST | `/auth/set-password` | Anyone with a valid invite link |
| GET, PUT | `/users/me` | Logged-in users |
| PUT | `/users/me/password` | Logged-in users |
| GET, POST | `/admin/users` | Admin |
| POST | `/admin/users/{id}/invite` | Admin |
| PATCH | `/admin/users/{id}` | Admin |
| GET | `/admin/overview` | Admin |

## Project structure

```
main.py            App setup, CORS and routers
database.py        Database connection and sessions
models.py          Database tables (SQLAlchemy)
schemas.py         Request and response shapes (Pydantic)
security.py        Password hashing, JWT tokens and role checks
email_sender.py    Invite emails
create_admin.py    Script to create the first admin
routers/           API endpoints, one file per area
alembic/           Database migrations
docs/plan.md       The project plan
```