# IncidentOps – Incident Management API

**A FastAPI-powered Incident and IT Operations Management System**

IncidentOps is a RESTful API application built with FastAPI and Python to streamline IT incident management, user administration, and operational support activities.

The application provides a structured platform for managing users, handling IT support requests, tracking incidents, and implementing secure authentication and role-based access control.

## Features

### 1. User Management
- User registration.
- User login and authentication.
- Password hashing and secure password verification.
- User profile management.
- Profile picture upload and deletion.
- JWT-based authentication.
- Secure logout with token revocation.

### 2. Authentication and Security
- JSON Web Token (JWT) authentication.
- Password hashing using Passlib and bcrypt.
- OAuth2 bearer token authentication.
- Token expiration.
- Token revocation during logout.
- Protected API endpoints.
- Role-Based Access Control (RBAC).

### 3. Incident and Ticket Management
- Create IT support tickets.
- Retrieve tickets belonging to the authenticated user.
- Retrieve individual tickets.
- Track ticket status.
- Assign tickets to users.
- Set ticket priorities.
- Record ticket creation and update timestamps.

### 4. Database Management
- SQLAlchemy ORM integration.
- Alembic database migrations.
- Relational database management.
- Structured database models and relationships.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | REST API framework |
| SQLAlchemy | ORM and database operations |
| Alembic | Database migrations |
| Pydantic | Data validation and serialization |
| PostgreSQL / SQLite | Database support |
| JWT (python-jose) | Token-based authentication |
| Passlib | Password hashing |
| bcrypt | Password hashing algorithm |
| Uvicorn | ASGI server |
| Pillow | Image processing |

## Project Structure

```text
IncidentOps/
│
├── api/
│   ├── __init__.py
│   ├── main.py
│   ├── auth.py
│   ├── dependencies.py
│   │
│   ├── core/
│   │   └── security.py
│   │
│   ├── db/
│   │   └── database.py
│   │
│   ├── models/
│   │   ├── user.py
│   │   ├── revokedToken.py
│   │   └── ticket.py
│   │
│   ├── schemas/
│   │
│   └── views/
│       ├── user.py
│       └── ticket.py
│
├── migrations/
│   ├── versions/
│   └── env.py
│
├── static/
│   └── profile_pictures/
│
├── tests/
│
├── alembic.ini
├── requirements.txt
├── .gitignore
└── README.md
```

*The structure above is illustrative; adjust it to match the actual repository.*

## Installation and Setup

### Prerequisites

Ensure you have the following installed:

- Python 3.10 or later.
- Git.
- pip.
- A supported relational database.

### 1. Clone the Repository

```bash
git clone https://github.com/muchumi/IncidentOps.git
```

Navigate into the project directory:

```bash
cd IncidentOps
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Configure your application secrets and database connection using environment variables.

Example:

```env
DATABASE_URL=your_database_connection_string
SECRET_KEY=your_secure_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

**Security:** Never commit your actual secret key, database credentials, or other sensitive configuration values to GitHub.

### 5. Run Database Migrations

Apply the database migrations:

```bash
alembic upgrade head
```

### 6. Start the Application

Run the development server:

```bash
python -m uvicorn api.main:app --reload
```

The application will be available at:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI automatically generates interactive API documentation.

| Documentation | URL |
|---|---|
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |

Use Swagger UI to explore endpoints, submit requests, and test authentication.

## Database Migrations

IncidentOps uses Alembic to manage database schema changes.

Generate a new migration:

```bash
alembic revision --autogenerate -m "migration description"
```

Apply migrations:

```bash
alembic upgrade head
```

Rollback the latest migration:

```bash
alembic downgrade -1
```

## Running Tests

Run the test suite using:

```bash
python -m pytest
```

## Security Considerations

- Passwords are stored as secure hashes rather than plaintext.
- Protected endpoints require valid authentication.
- JWT tokens have an expiration period.
- Revoked tokens are checked during authentication.
- User authorization is enforced through role-based access control.
- Sensitive configuration should be stored outside the source code.
- Uploaded profile pictures should be validated before storage.

## Future Enhancements

Planned improvements include:

- Incident lifecycle management.
- Advanced ticket assignment and escalation.
- Email notifications.
- Incident reporting and analytics dashboard.
- SLA monitoring and tracking.
- Audit logging.
- Advanced role and permission management.
- Integration with external IT service management platforms.

## Contributing

Contributions, suggestions, and bug reports are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Implement your changes.
4. Test your implementation.
5. Submit a pull request.

## License

This project is currently under development. Licensing terms will be specified separately.

---

**IncidentOps**

*Simplifying IT Incident Management and Operational Support.*