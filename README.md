# Task Manager API

A REST API for managing personal tasks, built with Django and Django REST Framework. It uses JWT authentication so each user can only access and manage their own tasks.

## What It Does
* **JWT Authentication:** User registration, login, and token refresh using `SimpleJWT`.
* **Private User Data:** Tasks are automatically tied to the logged-in user (`owner`), blocking unauthorized access to other users' records.
* **Filtering & Pagination:** Filter tasks by status or priority, search titles/descriptions, sort by due date or creation time, and paginate results (10 per page).
* **Swagger UI:** Auto-generated API docs at `/api/docs/` where you can authorize with a JWT and test endpoints directly.
* **Environment Config:** Uses `django-environ` to keep secrets and database URLs out of version control, supporting PostgreSQL with a local SQLite fallback.

## Tech Stack
* Python 3.13, Django 6.1, Django REST Framework
* `djangorestframework-simplejwt` (Auth)
* `drf-spectacular` (OpenAPI / Swagger UI)
* `django-filter` (Query filtering)
* `django-environ` & `psycopg` (Configuration & PostgreSQL)

## Quick Start

1. **Clone the repository and enter the folder:**
   ```bash
   git clone [https://github.com/frankinstien-05/REST-API-django-and-Python.git](https://github.com/frankinstien-05/REST-API-django-and-Python.git)
   cd REST-API-django-and-Python
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   source venv/Scripts/activate   # Windows (Git Bash)
   # source venv/bin/activate     # macOS / Linux
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   ```bash
   cp .env.example .env
   ```
   Open `.env` and set your `SECRET_KEY`. Leave `DATABASE_URL` commented out to use SQLite locally, or point it to your PostgreSQL instance.

5. **Run migrations and start the server:**
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

## API Endpoints

| Method | Endpoint | Access | Purpose |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/auth/register/` | Public | Create a new user account |
| `POST` | `/api/auth/login/` | Public | Get `access` and `refresh` JWT tokens |
| `POST` | `/api/auth/refresh/` | Public | Refresh an expired `access` token |
| `GET` | `/api/tasks/` | JWT Required | List your tasks (paginated) |
| `POST` | `/api/tasks/` | JWT Required | Create a new task |
| `GET` | `/api/tasks/{id}/` | JWT Required | View a specific task |
| `PATCH` / `PUT` | `/api/tasks/{id}/` | JWT Required | Update a task |
| `DELETE` | `/api/tasks/{id}/` | JWT Required | Delete a task |
| `GET` | `/api/docs/` | Public | Interactive Swagger documentation |

**Query Examples for `GET /api/tasks/`:**
* Filter: `?completed=false&priority=HIGH`
* Search: `?search=deploy`
* Sort: `?ordering=-created_at` or `?ordering=due_date`
* Page: `?page=2`

## Running Tests

Run the automated test suite (covers auth, permissions, data isolation, and search/filters):
```bash
python manage.py test
```