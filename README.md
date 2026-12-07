# Task Manager REST API

A RESTful backend service built with **Django 6.1** and **Django REST Framework**, featuring stateless JWT authentication, strict per-user data isolation, dynamic query filtering, OpenAPI 3 / Swagger documentation, environment-based configuration, and an automated test suite.

---

## Key Features

* **Authentication & Authorization:** Stateless JWT authentication (`djangorestframework-simplejwt`) with user registration, access/refresh token pairs, and automatic bearer token validation.
* **Object-Level Data Isolation:** Server-side owner binding (`perform_create`) and scoped querysets (`get_queryset`) prevent Insecure Direct Object Reference (IDOR) vulnerabilities—users can only read, modify, or delete their own tasks.
* **Rich Query Capabilities:** Supports exact field filtering (`completed`, `priority`), full-text search (`title`, `description`), multi-field ordering (`created_at`, `due_date`, `priority`), and page-number pagination (`PAGE_SIZE = 10`).
* **Interactive API Documentation:** Auto-generated OpenAPI 3 schema and Swagger UI (`/api/docs/`) via `drf-spectacular` with built-in JWT authorization support.
* **12-Factor Configuration:** Secrets, debug flags, allowed hosts, and database connections are externalized via `django-environ` with PostgreSQL support and automatic SQLite fallback for local development.
* **Automated Test Coverage:** Integration test suite (`APITestCase`) verifying registration, JWT issuance, unauthenticated access rejection, cross-user isolation, and query filtering.

---

## Tech Stack

* **Language & Framework:** Python 3.13, Django 6.1, Django REST Framework
* **Authentication:** `djangorestframework-simplejwt`
* **API Documentation:** `drf-spectacular` (OpenAPI 3 / Swagger UI)
* **Filtering & Search:** `django-filter`
* **Configuration & Database:** `django-environ`, PostgreSQL (`psycopg[binary]`) / SQLite

---

## Project Structure

```text
task_api/
├── config/                 # Project settings, root URL routing, ASGI/WSGI entrypoints
│   ├── settings.py
│   └── urls.py
├── tasks/                  # Core task management application
│   ├── migrations/
│   ├── models.py           # Task model with owner ForeignKey & priority choices
│   ├── serializers.py      # UserRegistrationSerializer & TaskSerializer
│   ├── views.py            # RegisterView & owner-scoped TaskViewSet
│   ├── urls.py             # DRF DefaultRouter endpoints
│   └── tests.py            # Automated API integration tests
├── .env.example            # Environment variable template
├── .gitignore
├── manage.py
└── requirements.txt
```

---

## Local Setup & Installation

### 1. Clone the Repository
```bash