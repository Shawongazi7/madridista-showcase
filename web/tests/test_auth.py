"""
Tests for user authentication and registration flows.
"""
import pytest
from django.contrib.auth.models import User
from django.test import Client
from rest_framework.test import APIClient


@pytest.fixture
def api_client():
    """Fixture for REST API client."""
    return APIClient()


@pytest.fixture
def client():
    """Fixture for Django test client."""
    return Client()


@pytest.fixture
def user_data():
    """Fixture for user registration data."""
    return {
        'username': 'testuser@example.com',
        'email': 'testuser@example.com',
        'password': 'securepassword123',
        'first_name': 'Test',
        'last_name': 'User',
    }


@pytest.mark.django_db
class TestUserRegistration:
    """Tests for user registration."""

    def test_user_registration_valid_data(self, api_client, user_data):
        """Test successful user registration with valid data."""
        response = api_client.post('/api/users/', user_data, format='json')
        assert response.status_code == 201
        assert 'user' in response.json()
        assert response.json()['user']['email'] == user_data['email']

    def test_user_registration_duplicate_email(self, api_client, user_data):
        """Test registration fails with duplicate email."""
        # Create first user
        api_client.post('/api/users/', user_data, format='json')

        # Try to create second user with same email
        response = api_client.post('/api/users/', user_data, format='json')
        assert response.status_code == 400

    def test_user_registration_missing_required_fields(self, api_client):
        """Test registration fails when required fields are missing."""
        invalid_data = {'email': 'test@example.com'}
        response = api_client.post('/api/users/', invalid_data, format='json')
        assert response.status_code == 400

    def test_user_registration_weak_password(self, api_client):
        """Test registration fails with weak password."""
        weak_password_data = {
            'username': 'test@example.com',
            'email': 'test@example.com',
            'password': '123',
            'first_name': 'Test',
            'last_name': 'User',
        }
        response = api_client.post('/api/users/', weak_password_data, format='json')
        assert response.status_code == 400

    def test_user_registration_html_form(self, client, user_data):
        """Test user registration through HTML form."""
        response = client.post(
            '/register.html',
            {
                'name': 'Test User',
                'email': user_data['email'],
                'password': user_data['password'],
                'confirmPassword': user_data['password'],
            },
        )
        # Should redirect on success
        assert response.status_code in [200, 302]


@pytest.mark.django_db
class TestUserLogin:
    """Tests for user login."""

    @pytest.fixture(autouse=True)
    def setup(self, user_data):
        """Create a test user for login tests."""
        User.objects.create_user(**user_data)

    def test_user_login_valid_credentials(self, api_client, user_data):
        """Test successful login with valid credentials."""
        response = api_client.post(
            '/api/users/login/',
            {
                'email': user_data['email'],
                'password': user_data['password'],
            },
            format='json',
        )
        assert response.status_code == 200
        assert 'user' in response.json()

    def test_user_login_invalid_email(self, api_client):
        """Test login fails with invalid email."""
        response = api_client.post(
            '/api/users/login/',
            {'email': 'nonexistent@example.com', 'password': 'password123'},
            format='json',
        )
        assert response.status_code == 401

    def test_user_login_invalid_password(self, api_client, user_data):
        """Test login fails with wrong password."""
        response = api_client.post(
            '/api/users/login/',
            {
                'email': user_data['email'],
                'password': 'wrongpassword',
            },
            format='json',
        )
        assert response.status_code == 401

    def test_user_login_missing_credentials(self, api_client):
        """Test login fails with missing credentials."""
        response = api_client.post('/api/users/login/', {}, format='json')
        assert response.status_code == 400

    def test_user_login_html_form(self, client, user_data):
        """Test user login through HTML form."""
        response = client.post(
            '/login.html',
            {
                'email': user_data['email'],
                'password': user_data['password'],
            },
        )
        # Should redirect or show login page with messages
        assert response.status_code in [200, 302]


@pytest.mark.django_db
class TestUserProfile:
    """Tests for user profile operations."""

    @pytest.fixture(autouse=True)
    def setup(self, api_client, user_data):
        """Create and authenticate a test user."""
        self.user = User.objects.create_user(**user_data)
        self.api_client = api_client
        self.api_client.force_authenticate(user=self.user)

    def test_get_user_profile(self, api_client):
        """Test getting current user profile."""
        api_client.force_authenticate(user=self.user)
        response = api_client.get('/api/users/profile/')
        assert response.status_code == 200
        assert response.json()['email'] == self.user.email

    def test_change_password_valid(self, api_client, user_data):
        """Test successful password change."""
        api_client.force_authenticate(user=self.user)
        response = api_client.post(
            '/api/users/change_password/',
            {
                'old_password': user_data['password'],
                'new_password': 'newsecurepassword123',
                'confirm_password': 'newsecurepassword123',
            },
            format='json',
        )
        assert response.status_code == 200

    def test_change_password_wrong_old_password(self, api_client):
        """Test password change fails with wrong old password."""
        api_client.force_authenticate(user=self.user)
        response = api_client.post(
            '/api/users/change_password/',
            {
                'old_password': 'wrongoldpassword',
                'new_password': 'newsecurepassword123',
                'confirm_password': 'newsecurepassword123',
            },
            format='json',
        )
        assert response.status_code == 400

    def test_change_password_mismatch(self, api_client, user_data):
        """Test password change fails when new passwords don't match."""
        api_client.force_authenticate(user=self.user)
        response = api_client.post(
            '/api/users/change_password/',
            {
                'old_password': user_data['password'],
                'new_password': 'newsecurepassword123',
                'confirm_password': 'different123',
            },
            format='json',
        )
        assert response.status_code == 400
