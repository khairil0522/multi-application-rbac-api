# Multi-Application RBAC API

Centralized Role-Based Access Control (RBAC) API designed to provide reusable authentication, authorization, role, permission, and audit capabilities across multiple applications.

The project is built as a standalone backend service so that different applications can share a common identity and authorization infrastructure without implementing RBAC independently.

---

## 🚀 Project Overview

Multi-Application RBAC API provides centralized APIs for managing:

- User authentication
- User management
- Roles
- Permissions
- Role-permission assignments
- User-role assignments
- Authorization
- Authentication and RBAC audit trails

The system is designed to evolve toward **application-scoped authorization**, allowing the same user to have different roles and permissions depending on the application they access.

Example:

```text
User
 ├── StockGuard
 │    └── ADMIN
 │
 └── HRMS
      └── HR_ADMIN
```

This allows one identity to be reused across multiple applications while keeping authorization boundaries separate.

---

## ✨ Features

### Authentication

- [x] JWT-based authentication
- [x] User registration
- [x] User login
- [x] Retrieve authenticated user
- [x] Retrieve authenticated user's roles
- [x] Retrieve authenticated user's permissions
- [x] Bearer token authentication
- [x] Authentication audit logging

### User Management

- [x] User model
- [x] User creation
- [x] User retrieval
- [x] User update
- [x] User soft deactivation
- [x] User blocking
- [x] User-role assignment

### Role Management

- [x] Role listing
- [x] Role detail
- [x] Custom role creation
- [x] Role update
- [x] Role activation/deactivation
- [x] Protected system role handling

### Permission Management

- [x] Permission management
- [x] Role-permission assignment
- [x] Bulk permission assignment
- [x] Permission removal
- [x] Duplicate assignment prevention
- [x] Permission enforcement at API level

### RBAC Authorization

Authorization is enforced by backend dependencies.

The `require_permission()` dependency verifies whether the authenticated user has the required permission before the endpoint executes.

Example permission:

```text
dashboard.read
```

A valid JWT without the required permission results in:

```text
403 Forbidden
```

Invalid, expired, malformed, or inactive-user authentication attempts result in:

```text
401 Unauthorized
```

A user with the `*` permission is treated as having full permission access.

### Audit Trail

- [x] Authentication audit logging
- [x] User activity audit logging
- [x] RBAC activity audit logging
- [x] Role assignment audit trail
- [x] Role-permission assignment/removal audit trail
- [x] USER and SYSTEM actors
- [x] Event severity
- [x] Event metadata
- [x] Transaction-aware audit logging

Audit records can capture:

- Actor
- Event type
- Action
- Target entity
- Target entity ID
- Event metadata
- Severity
- Timestamp

---

## 🏗️ RBAC Architecture

The current RBAC relationship is:

```text
User
  │
  ▼
UserRole
  │
  ▼
Role
  │
  ▼
RolePermission
  │
  ▼
Permission
```

The planned multi-application architecture extends this model with an application boundary:

```text
User
  │
  ├───────────────┐
  ▼               ▼
Application A   Application B
  │               │
  ▼               ▼
Role            Role
  │               │
  ▼               ▼
Permission      Permission
```

This allows authorization rules to be isolated per application while maintaining a centralized identity.

---

## 🔐 Authentication & Authorization

### Authentication

```text
POST /api/v1/auth/login
GET  /api/v1/auth/me
GET  /api/v1/auth/roles
GET  /api/v1/auth/permissions
POST /api/v1/auth/register
```

Authentication uses JWT with the HTTP Bearer token scheme.

### Authorization

Backend authorization is performed using role-based permissions.

Protected endpoints use:

```python
require_permission(...)
```

The dependency validates the authenticated user's permission before the request reaches the protected endpoint.

---

## 🔌 API Overview

Base URL:

```text
http://localhost:8000/api/v1
```

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/login` | Authenticate user and obtain JWT |
| POST | `/auth/register` | Register a user |
| GET | `/auth/me` | Get authenticated user |
| GET | `/auth/roles` | Get authenticated user's roles |
| GET | `/auth/permissions` | Get authenticated user's permissions |

### Role Management

| Method | Endpoint | Permission | Description |
|---|---|---|---|
| GET | `/roles/` | `role.read` | Retrieve roles |
| GET | `/roles/{role_id}` | `role.read` | Retrieve role |
| POST | `/roles/` | `role.create` | Create custom role |
| PATCH | `/roles/{role_id}` | `role.update` | Update role |
| PATCH | `/roles/{role_id}/status` | `role.status` | Activate/deactivate role |

### Role-Permission Management

| Method | Endpoint | Permission | Description |
|---|---|---|---|
| GET | `/roles/{role_id}/permissions` | `permission.manage` | Retrieve permissions and assignment status |
| POST | `/roles/{role_id}/permissions` | `permission.manage` | Assign permissions |
| DELETE | `/roles/{role_id}/permissions` | `permission.manage` | Remove permissions |

### User Management

| Method | Endpoint | Permission | Description |
|---|---|---|---|
| GET | `/users` | `user.read` | Retrieve users |
| GET | `/users/{user_id}` | `user.read` | Retrieve user details |
| POST | `/users` | `user.create` | Create user |
| PATCH | `/users/{user_id}` | `user.update` | Update user |
| PATCH | `/users/{user_id}/role` | `user.assign` | Assign user role |
| DELETE | `/users/{user_id}` | `user.status` | Deactivate user |

---

## 🧰 Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, FastAPI |
| ORM | SQLAlchemy 2.0 |
| Database | PostgreSQL |
| Migration | Alembic |
| Validation | Pydantic |
| Authentication | JWT |
| Cache | Redis |
| Containerization | Docker, Docker Compose |
| API Documentation | Swagger UI |

---

## 🧱 Project Structure

```text
app/
├── api/
│   └── v1/
├── audit/
├── core/
├── db/
├── dependencies/
├── errors/
├── models/
├── repositories/
├── schemas/
├── services/
└── main.py
```

### Responsibilities

| Layer | Responsibility |
|---|---|
| API | HTTP endpoints and request/response handling |
| Schema | Request validation and response serialization |
| Service | Business logic and transaction handling |
| Repository | Database query and data-access operations |
| Model | Database structure and relationships |
| Dependency | Authentication and authorization |
| Audit | Authentication, user, and RBAC activity logging |
| Core | Security, configuration, and infrastructure |

---

## 🗄️ Database Architecture

The API uses SQLAlchemy 2.0 with asynchronous database access.

Database sessions are provided through FastAPI dependency injection.

```python
async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as db:
        yield db
```

Database operations use asynchronous SQLAlchemy APIs:

```python
result = await db.scalars(statement)
items = result.all()
```

Write operations use explicit transaction handling at the service layer.

---

## 🐳 Docker Environment

The project supports a containerized development environment using Docker Compose.

### Services

| Service | Purpose |
|---|---|
| FastAPI | RBAC API |
| PostgreSQL | Persistent database |
| Redis | Cache/infrastructure |

Python output buffering is disabled in the Docker environment using:

```dockerfile
ENV PYTHONUNBUFFERED=1
```

This allows application output to be emitted immediately when inspecting container logs.

---

## 🖥️ Running the Application

### Install dependencies

```bash
pip install -r requirements.txt
```

Configure environment variables using:

```text
.env
```

based on:

```text
.env.example
```

### Run migrations

```bash
alembic upgrade head
```

### Start the API

```bash
uvicorn app.main:app --reload
```

### Swagger

```text
http://localhost:8000/docs
```

### Docker

```bash
docker compose build
docker compose up -d --build
docker compose ps
docker compose logs -f api
```

Stop the environment:

```bash
docker compose down
```

---

## 🗺️ Roadmap

### RBAC Foundation

- [x] JWT authentication
- [x] User management
- [x] Role management
- [x] Permission management
- [x] User-role assignment
- [x] Role-permission assignment
- [x] Backend permission enforcement
- [x] Audit trail
- [x] Authentication audit logging
- [x] RBAC audit logging

### Multi-Application Authorization

- [ ] Application model
- [ ] Application management API
- [ ] Application-scoped roles
- [ ] Application-scoped permissions
- [ ] Application-aware authorization
- [ ] User role assignment per application
- [ ] Permission isolation between applications

### Infrastructure

- [ ] Redis permission caching
- [ ] Permission cache invalidation
- [ ] Docker production configuration
- [ ] Automated integration testing
- [ ] CI/CD pipeline

---

## 🎯 Project Goals

This project focuses on building reusable backend authorization infrastructure with:

- Centralized authentication
- Role-Based Access Control
- Permission-based authorization
- Multi-application authorization
- Auditability
- Clean separation of concerns
- Asynchronous database access
- Transaction management
- Repository pattern
- Containerized development

The long-term goal is to provide a reusable authorization service that can be integrated by multiple backend applications without duplicating authentication and RBAC logic.

---

## 📌 Project Status

**Active Development**

The current version provides the foundation for centralized JWT authentication, user management, role management, permission management, backend authorization, and audit logging.

Multi-application authorization is currently under development.

---

*Built with Python, FastAPI, PostgreSQL, SQLAlchemy, Docker, Redis and JWT.*
