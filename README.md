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