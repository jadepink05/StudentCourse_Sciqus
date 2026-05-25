# Student and Course Management Backend

A FastAPI backend for managing students, courses, authentication, and role-based access.

## Features
- Create and manage courses
- Add student with course assignment
- Update student and course mapping
- Retrieve students with course details
- Retrieve students by course
- JWT authentication
- Role-based access control for ADMIN and STUDENT
- SQL scripts included for PostgreSQL

## Tech Stack
- FastAPI
- SQLAlchemy
- SQLite by default for quick local run
- PostgreSQL SQL scripts included in `/sql`

## Project Structure
- `app/main.py` → app entry point
- `app/routers/` → API routes
- `app/models/` → database models
- `app/schemas/` → request/response models
- `app/services/` → business logic
- `sql/schema.sql` → PostgreSQL schema
- `sql/procedures.sql` → optional stored procedures

## Setup

### 1. Create virtual environment
```bash
python -m venv venv
```

### 2. Activate it
Windows:
```bash
venv\Scripts\activate
```

Mac/Linux:
```bash
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Create `.env`
Copy `.env.example` to `.env` and change the secret key if needed.

### 5. Run the server
```bash
uvicorn app.main:app --reload
```

Open:
- Swagger: `http://127.0.0.1:8000/docs`
- Redoc: `http://127.0.0.1:8000/redoc`

## Authentication
Use JWT Bearer token in Swagger or Postman.

### Login
`POST /auth/login`

Body:
```json
{
  "username": "admin",
  "password": "admin123"
}
```

## Roles
### ADMIN
Can:
- create/update/delete courses
- create/update/delete students
- view all students
- view students by course

### STUDENT
Can:
- view own profile
- view own course

## Database Notes
The Python app uses SQLAlchemy models and creates tables automatically on startup.

For PostgreSQL, use the files in the `/sql` folder.

## Sample API Flow
1. Create course
2. Create student under a course
3. Login
4. View all students with course details
5. Update student course
6. Delete student

## Testing
Use Postman or Swagger to test:
- `POST /courses`
- `POST /students`
- `GET /students`
- `GET /students/course/{course_id}`
- `PUT /students/{student_id}`
- `DELETE /students/{student_id}`
- `GET /students/me/profile`

## Notes
- Deleting a course is blocked if students are linked to it.
- Student endpoints are restricted using role checks.
- Transactions are handled through commit/rollback in the service layer.
