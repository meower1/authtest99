# FastAPI Authentication Backend

A production-ready FastAPI authentication backend with JWT tokens, PostgreSQL database, and Docker support.

## Features

- **User Registration & Authentication**: Secure user registration with email and username validation
- **JWT Token Authentication**: Access and refresh tokens for secure API access
- **Password Hashing**: Bcrypt password hashing for security
- **PostgreSQL Database**: Reliable and scalable database storage
- **Clean Architecture**: Well-organized code structure following best practices
- **Docker Support**: Fully containerized application with Docker Compose
- **Comprehensive Tests**: Full test coverage with pytest
- **API Documentation**: Auto-generated OpenAPI (Swagger) documentation

## Tech Stack

- **FastAPI 0.115.5**: Modern, fast web framework
- **Python 3.11**: Latest stable Python version
- **PostgreSQL 16**: Robust relational database
- **SQLAlchemy 2.0**: Powerful ORM
- **Pydantic 2.10**: Data validation
- **python-jose**: JWT token handling
- **passlib + bcrypt**: Secure password hashing
- **Docker & Docker Compose**: Containerization

## Project Structure

```
tempuso/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry point
│   ├── api/
│   │   └── v1/
│   │       ├── __init__.py
│   │       ├── auth.py         # Authentication endpoints
│   │       └── users.py        # User management endpoints
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py           # Application configuration
│   │   └── security.py         # Password hashing utilities
│   ├── db/
│   │   ├── __init__.py
│   │   └── session.py          # Database session management
│   ├── models/
│   │   ├── __init__.py
│   │   └── user.py             # User database model
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── token.py            # Token schemas
│   │   └── user.py             # User schemas
│   └── services/
│       ├── __init__.py
│       ├── auth.py             # Authentication service
│       └── user.py             # User service
├── tests/
│   ├── __init__.py
│   ├── conftest.py             # Test configuration
│   ├── test_auth.py            # Authentication tests
│   ├── test_main.py            # Main app tests
│   └── test_users.py           # User endpoint tests
├── .env                        # Environment variables
├── .env.example                # Example environment variables
├── .gitignore
├── docker-compose.yml
├── Dockerfile
├── pytest.ini
└── requirements.txt
```

## Getting Started

### Prerequisites

- Docker and Docker Compose installed on your machine
- Git (optional, for cloning)

### Installation

1. **Clone or navigate to the project directory**:
   ```bash
   cd tempuso
   ```

2. **Copy the example environment file**:
   ```bash
   cp .env.example .env
   ```

3. **Update environment variables** (optional):
   Edit `.env` file to customize settings:
   ```env
   DATABASE_URL=postgresql://postgres:postgres@db:5432/auth_db
   SECRET_KEY=your-secret-key-here-change-in-production
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   REFRESH_TOKEN_EXPIRE_DAYS=7
   ```

4. **Build and start the containers**:
   ```bash
   docker-compose up --build -d
   ```

5. **Verify the services are running**:
   ```bash
   docker-compose ps
   ```

## Usage

### API Endpoints

The API will be available at `http://localhost:8000`

#### Interactive Documentation
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

#### Health Check
```bash
curl http://localhost:8000/health
```

#### Register a New User
```bash
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "username": "johndoe",
    "password": "securepassword123",
    "full_name": "John Doe"
  }'
```

#### Login
```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -d "username=johndoe&password=securepassword123"
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

#### Get Current User Info (Protected Route)
```bash
curl http://localhost:8000/api/v1/users/me \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

#### Update Current User
```bash
curl -X PUT http://localhost:8000/api/v1/users/me \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "full_name": "Jane Doe",
    "email": "jane@example.com"
  }'
```

#### Refresh Access Token
```bash
curl -X POST http://localhost:8000/api/v1/auth/refresh \
  -H "Content-Type: application/json" \
  -d '{
    "refresh_token": "YOUR_REFRESH_TOKEN"
  }'
```

## Running Tests

### Run all tests inside the Docker container:
```bash
docker-compose exec web pytest -v
```

### Run specific test file:
```bash
docker-compose exec web pytest tests/test_auth.py -v
```

### Run with coverage:
```bash
docker-compose exec web pytest --cov=app tests/
```

## Development

### View Application Logs
```bash
docker-compose logs -f web
```

### View Database Logs
```bash
docker-compose logs -f db
```

### Access the Database
```bash
docker-compose exec db psql -U postgres -d auth_db
```

### Stop the Services
```bash
docker-compose down
```

### Stop and Remove Volumes (clears database)
```bash
docker-compose down -v
```

## Security Considerations

- **Change the SECRET_KEY**: The default secret key in `.env.example` should be changed in production
- **Use HTTPS**: Always use HTTPS in production environments
- **Environment Variables**: Never commit `.env` file to version control
- **Password Policy**: Consider implementing stronger password requirements
- **Rate Limiting**: Add rate limiting for authentication endpoints in production
- **CORS**: Update CORS settings in `app/main.py` to restrict origins in production

## API Documentation

Once the application is running, you can access:
- **Swagger UI**: http://localhost:8000/docs (interactive API testing)
- **ReDoc**: http://localhost:8000/redoc (API documentation)

## Database Schema

### Users Table
- `id`: Integer (Primary Key)
- `email`: String (Unique)
- `username`: String (Unique)
- `hashed_password`: String
- `full_name`: String (Optional)
- `is_active`: Boolean (Default: True)
- `is_superuser`: Boolean (Default: False)
- `created_at`: DateTime
- `updated_at`: DateTime

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests to ensure everything works
5. Submit a pull request

## License

This project is provided as-is for educational and development purposes.

## Troubleshooting

### Port Already in Use
If port 8000 or 5432 is already in use, modify the ports in `docker-compose.yml`

### Database Connection Issues
Ensure the database container is healthy:
```bash
docker-compose ps
docker-compose logs db
```

### Permission Issues
If you encounter permission issues, ensure Docker has proper permissions on your system.

## Contact

For questions or issues, please open an issue in the repository.
