"""Integration tests for API endpoints."""

import pytest
from httpx import AsyncClient


class TestAuthAPI:
    """Integration tests for authentication API."""
    
    @pytest.mark.asyncio
    async def test_signup_success(self, client: AsyncClient):
        """Test successful user registration."""
        # Arrange
        payload = {
            "email": "test@example.com",
            "phone_number": "+1234567890",
            "password": "SecurePass123!",
            "first_name": "John",
            "last_name": "Doe",
        }
        
        # Act
        response = await client.post("/api/auth/signup", json=payload)
        
        # Assert
        assert response.status_code == 201
        data = response.json()
        assert data["user"]["email"] == "test@example.com"
        assert data["user"]["first_name"] == "John"
        assert data["user"]["email_verified"] is False
        assert data["user"]["phone_verified"] is False
    
    @pytest.mark.asyncio
    async def test_signup_duplicate_email(self, client: AsyncClient):
        """Test signup with duplicate email."""
        # Arrange
        payload = {
            "email": "test@example.com",
            "phone_number": "+1234567890",
            "password": "SecurePass123!",
            "first_name": "John",
            "last_name": "Doe",
        }
        
        # Act
        await client.post("/api/auth/signup", json=payload)
        response = await client.post("/api/auth/signup", json=payload)
        
        # Assert
        assert response.status_code == 409
    
    @pytest.mark.asyncio
    async def test_signup_invalid_password(self, client: AsyncClient):
        """Test signup with weak password."""
        # Arrange
        payload = {
            "email": "test@example.com",
            "phone_number": "+1234567890",
            "password": "weak",
            "first_name": "John",
            "last_name": "Doe",
        }
        
        # Act
        response = await client.post("/api/auth/signup", json=payload)
        
        # Assert
        assert response.status_code == 422
    
    @pytest.mark.asyncio
    async def test_login_success(self, client: AsyncClient, db_session):
        """Test successful login."""
        # Arrange - Create user first
        signup_payload = {
            "email": "test@example.com",
            "phone_number": "+1234567890",
            "password": "SecurePass123!",
            "first_name": "John",
            "last_name": "Doe",
        }
        await client.post("/api/auth/signup", json=signup_payload)
        
        # Manually verify user in DB
        from sqlmodel import select
        from src.infrastructure.database.models import UserModel
        
        stmt = select(UserModel).where(UserModel.email == "test@example.com")
        result = await db_session.execute(stmt)
        user = result.scalar_one()
        user.status = "active"
        user.email_verified = True
        user.phone_verified = True
        db_session.add(user)
        await db_session.commit()
        
        login_payload = {
            "email": "test@example.com",
            "password": "SecurePass123!",
        }
        
        # Act
        response = await client.post("/api/auth/login", json=login_payload)
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert "refresh_token" in data
        assert data["token_type"] == "bearer"
    
    @pytest.mark.asyncio
    async def test_login_invalid_credentials(self, client: AsyncClient):
        """Test login with invalid credentials."""
        # Arrange
        payload = {
            "email": "nonexistent@example.com",
            "password": "WrongPassword123!",
        }
        
        # Act
        response = await client.post("/api/auth/login", json=payload)
        
        # Assert
        assert response.status_code == 401
    
    @pytest.mark.asyncio
    async def test_get_me_authenticated(self, client: AsyncClient, db_session):
        """Test getting current user profile."""
        # Arrange - Create user and login
        signup_payload = {
            "email": "test@example.com",
            "phone_number": "+1234567890",
            "password": "SecurePass123!",
            "first_name": "John",
            "last_name": "Doe",
        }
        await client.post("/api/auth/signup", json=signup_payload)
        
        # Manually verify user in DB
        from sqlmodel import select
        from src.infrastructure.database.models import UserModel
        
        stmt = select(UserModel).where(UserModel.email == "test@example.com")
        result = await db_session.execute(stmt)
        user = result.scalar_one()
        user.status = "active"
        user.email_verified = True
        user.phone_verified = True
        db_session.add(user)
        await db_session.commit()
        
        login_response = await client.post("/api/auth/login", json={
            "email": "test@example.com",
            "password": "SecurePass123!",
        })
        token = login_response.json()["access_token"]
        
        # Act
        response = await client.get(
            "/api/auth/me",
            headers={"Authorization": f"Bearer {token}"}
        )
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["email"] == "test@example.com"
        assert data["first_name"] == "John"
    
    @pytest.mark.asyncio
    async def test_get_me_unauthenticated(self, client: AsyncClient):
        """Test getting profile without authentication."""
        # Act
        response = await client.get("/api/auth/me")
        
        # Assert
        assert response.status_code == 403
    
    @pytest.mark.asyncio
    async def test_health_check(self, client: AsyncClient):
        """Test health check endpoint."""
        # Act
        response = await client.get("/health")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
