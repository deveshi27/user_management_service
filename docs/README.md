# 🧾 User Management Service (Progress Overview)

## Overview
This microservice is developed using **FastAPI**, **SQLAlchemy**, and **Alembic** for database migrations.  
Its primary goal is to manage users and handle authentication (login, signup, token generation, and refresh), with secure access control for protected routes.

So far, the following core functionalities have been implemented and verified.

---

## 1. User Module
**Location:** `services/users/`

### Implemented Files
- `models.py` – SQLAlchemy model for the `User` table  
- `schemas.py` – Pydantic schemas for request and response validation  
- `service.py` – Core business logic for CRUD operations  
- `api/user/v1.py` – Routes to handle user APIs  

### Functionalities Implemented
✅ Create a new user (with password hashing using **Argon2**)  
✅ Retrieve all users  
✅ Get user by ID  
✅ Update user details  
✅ Delete user by ID  
✅ Proper **HTTPException** handling with meaningful status codes  
✅ Structured service layer to maintain clean separation between logic and routing  
✅ **Protected routes**: Some routes now require authentication using JWT tokens  

### Key Highlights
- Passwords are never stored in plain text.  
- Data validation is done using Pydantic schemas.  
- All routes return structured response models (`UserResponse`) excluding sensitive data such as password or internal IDs.  
- CRUD operations can be called either directly via user APIs or via auth signup flow for protected access.

---

## 2. Authentication Module
**Location:** `services/auth/jwt/` and `api/auth/v1.py`

### Implemented Files
- `service.py` – Handles login, signup, authentication, and token refresh  
- `schemas.py` – Defines request/response structures for authentication APIs  
- `utils.py` – Utility functions for hashing, verifying, and creating JWTs  

### Functionalities Implemented
✅ User signup via `/auth/signup`  
✅ User login via **email or username** and password  
✅ Generates **access** and **refresh tokens** using JWT  
✅ Refresh endpoint to generate a new access token from a valid refresh token  
✅ Authentication error handling with proper status codes (`401 Unauthorized`)  

### Key Highlights
- Uses **Argon2** for password hashing and verification.  
- JWT tokens are generated with custom expiry durations defined in `core/config.py`.  
- Access and refresh tokens are signed using separate secret keys for better security.  
- Signup route internally uses the user service to create a new user with hashed password.  
- Login route expects form data (application/x-www-form-urlencoded) instead of JSON, compatible with Swagger OAuth2 password flow.
---

## 3. Dependencies & Protected Routes
**Location:** `core/common/dependencies.py`  

### Implemented Features
✅ `get_current_user` dependency – extracts user info from access token and validates it  
✅ Ensures protected routes are accessible only to authenticated users  
✅ Can be applied using FastAPI `Depends` in any route to enforce authentication  

---

## 4. Utility Functions
**Location:** `core/common/utils.py`

### Includes
- `hash_password()` – Hash password using Argon2  
- `verify_password()` – Verify plain password against hashed one  
- `create_access_token()` – Generate short-lived JWT access token  
- `create_refresh_token()` – Generate long-lived JWT refresh token  

---

## 5. Current API Routes

### User APIs (`/users`)
| Method | Endpoint | Description | Notes |
|--------|-----------|-------------|------|
| `POST` | `/users/` | Create new user | Can be used internally for signup |
| `GET` | `/users/` | Get all users | Protected route – requires valid JWT |
| `GET` | `/users/{id}` | Get user by ID | Protected route |
| `PUT` | `/users/{id}` | Update user details | Protected route |
| `DELETE` | `/users/{id}` | Delete user | Protected route |
| `GET` | `/users/health` | Health check | Public route |

### Auth APIs (`/auth`)
| Method | Endpoint | Description | Notes |
|--------|-----------|-------------|------|
| `POST` | `/auth/signup` | Register new user | Public route, uses user service internally |
| `POST` | `/auth/login` | Authenticate user and generate tokens | Public route |
| `POST` | `/auth/refresh-token` | Generate new access token using refresh token | Public route |

---

## 6. Tech Stack
- **FastAPI** – Web framework  
- **SQLAlchemy** – ORM  
- **Alembic** – Database migrations  
- **PostgreSQL** – Database  
- **Passlib (Argon2)** – Secure password hashing  
- **Python-JOSE** – JWT handling  

---
