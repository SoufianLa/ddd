# FastAPI Clean Architecture Authentication System

A production-ready REST API built with Python FastAPI and PostgreSQL, following Clean Architecture principles with strict separation of concerns.

## 🏗️ Architecture

This project implements **Clean Architecture** with the following layers:

```
┌─────────────────────────────────────────────────────────┐
│                   Presentation Layer                     │
│              (API Routes, Controllers)                   │
├─────────────────────────────────────────────────────────┤
│                   Application Layer                      │
│              (Use Cases, DTOs, Interfaces)               │
├─────────────────────────────────────────────────────────┤
│                     Domain Layer                         │
│         (Entities, Value Objects, Repositories)          │
├─────────────────────────────────────────────────────────┤
│                  Infrastructure Layer                    │
│        (Database, External Services, Security)           │
└─────────────────────────────────────────────────────────┘
```

### Layer Responsibilities

- **Domain Layer**: Core business logic, entities, value objects, and repository interfaces
- **Application Layer**: Use cases, DTOs, and service interfaces
- **Infrastructure Layer**: Database implementation, external services, security
- **Presentation Layer**: API endpoints, request/response handling, middleware

## ✨ Features

- ✅ User registration with email and phone verification
- ✅ JWT-based authentication
- ✅ Email verification workflow
- ✅ Phone number verification workflow
- ✅ Secure password hashing with bcrypt
- ✅ Input validation with Pydantic
- ✅ Async database operations with SQLAlchemy
- ✅ Database migrations with Alembic
- ✅ Comprehensive test suite (unit + integration)
- ✅ Docker containerization
- ✅ SOLID principles and dependency injection

## 🚀 Quick Start

### Prerequisites

- Docker and Docker Compose
- Python 3.11+ (for local development)

### Running with Docker (Recommended)

1. **Clone the repository**
   ```bash
   cd /path/to/project
   ```

2. **Create environment file**
   ```bash
   cp .env.example .env
   ```

3. **Start the application**
   ```bash
   docker-compose up --build
   ```

4. **Access the API**
   - API: http://localhost:8000
   - Interactive docs: http://localhost:8000/docs
   - Alternative docs: http://localhost:8000/redoc

### Local Development Setup

1. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

4. **Start PostgreSQL**
   ```bash
   docker-compose up postgres -d
   ```

5. **Run migrations**
   ```bash
   alembic upgrade head
   ```

6. **Start the application**
   ```bash
   uvicorn src.main:app --reload
   ```

## 📚 API Endpoints

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/signup` | Register a new user |
| POST | `/api/auth/login` | Login and get JWT tokens |
| POST | `/api/auth/verify-email` | Verify email address |
| POST | `/api/auth/verify-phone` | Verify phone number |
| GET | `/api/auth/me` | Get current user profile |

### Health

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check |
| GET | `/` | API information |

## 🧪 Testing

### Run all tests
```bash
pytest
```

### Run with coverage
```bash
pytest --cov=src --cov-report=html
```

### Run specific test categories
```bash
# Unit tests only
pytest tests/unit/

# Integration tests only
pytest tests/integration/
```

## 📁 Project Structure

```
.
├── src/
│   ├── domain/              # Domain layer
│   │   ├── entities/        # Business entities
│   │   ├── value_objects/   # Value objects
│   │   ├── repositories/    # Repository interfaces
│   │   └── exceptions.py    # Domain exceptions
│   ├── application/         # Application layer
│   │   ├── use_cases/       # Business use cases
│   │   ├── dtos/            # Data transfer objects
│   │   └── interfaces/      # Service interfaces
│   ├── infrastructure/      # Infrastructure layer
│   │   ├── database/        # Database models & connection
│   │   ├── repositories/    # Repository implementations
│   │   ├── services/        # External services
│   │   └── security/        # Security utilities
│   ├── presentation/        # Presentation layer
│   │   └── api/             # API routes & middleware
│   ├── config.py            # Configuration
│   └── main.py              # Application entry point
├── tests/
│   ├── unit/                # Unit tests
│   ├── integration/         # Integration tests
│   └── conftest.py          # Test configuration
├── alembic/                 # Database migrations
├── docker/                  # Docker configuration
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── requirements.txt
└── README.md
```

## 🔧 Configuration

Configuration is managed through environment variables. See `.env.example` for all available options:

- `DATABASE_URL`: PostgreSQL connection string
- `JWT_SECRET_KEY`: Secret key for JWT tokens (change in production!)
- `JWT_ALGORITHM`: JWT algorithm (default: HS256)
- `JWT_ACCESS_TOKEN_EXPIRE_MINUTES`: Access token expiration
- `JWT_REFRESH_TOKEN_EXPIRE_DAYS`: Refresh token expiration

## 🔐 Security Best Practices

- ✅ Password hashing with bcrypt (12 rounds)
- ✅ JWT token-based authentication
- ✅ Environment-based configuration
- ✅ SQL injection prevention (SQLAlchemy ORM)
- ✅ Input validation with Pydantic
- ✅ Non-root Docker user
- ✅ CORS configuration
- ✅ Secure password requirements

## 📝 Database Migrations

### Create a new migration
```bash
alembic revision --autogenerate -m "Description"
```

### Apply migrations
```bash
alembic upgrade head
```

### Rollback migration
```bash
alembic downgrade -1
```

## 🔌 Integrating External Services

The project includes placeholder implementations for email and SMS services. To integrate real services:

### Email Service (SendGrid example)
```python
# src/infrastructure/services/email_service.py
import sendgrid
from sendgrid.helpers.mail import Mail

class EmailService(IEmailService):
    def __init__(self):
        self.client = sendgrid.SendGridAPIClient(api_key=settings.sendgrid_api_key)
    
    async def send_verification_email(self, to_email: str, token: str, user_name: str) -> bool:
        message = Mail(...)
        response = self.client.send(message)
        return response.status_code == 202
```

### SMS Service (Twilio example)
```python
# src/infrastructure/services/sms_service.py
from twilio.rest import Client

class SMSService(ISMSService):
    def __init__(self):
        self.client = Client(settings.twilio_account_sid, settings.twilio_auth_token)
    
    async def send_verification_sms(self, to_phone: str, code: str) -> bool:
        message = self.client.messages.create(...)
        return message.status == 'sent'
```

## 🚢 Deployment

### Production Checklist

- [ ] Change `JWT_SECRET_KEY` to a strong random value
- [ ] Set `DEBUG=False`
- [ ] Configure production database
- [ ] Set up HTTPS/TLS
- [ ] Configure CORS for production domains
- [ ] Set up monitoring and logging
- [ ] Configure backup strategy
- [ ] Integrate real email/SMS services

### Docker Production Build
```bash
docker build -t fastapi-auth:latest .
docker run -p 8000:8000 --env-file .env fastapi-auth:latest
```

## 🤝 Contributing

This project follows Clean Architecture and SOLID principles. When contributing:

1. Maintain layer separation
2. Follow dependency inversion
3. Write tests for new features
4. Update documentation
5. Follow existing code style

## 📄 License

MIT License - feel free to use this project for learning or production.

## 🙏 Acknowledgments

Built with:
- [FastAPI](https://fastapi.tiangolo.com/)
- [SQLAlchemy](https://www.sqlalchemy.org/)
- [Pydantic](https://pydantic-docs.helpmanual.io/)
- [Alembic](https://alembic.sqlalchemy.org/)
- [PostgreSQL](https://www.postgresql.org/)
