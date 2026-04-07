"""
Tests for models and database operations.
"""
import pytest
from django.contrib.auth.models import User
from web.models import ContactMessage


@pytest.mark.django_db
class TestContactMessageModel:
    """Tests for ContactMessage model."""

    def test_create_contact_message(self):
        """Test creating a contact message."""
        message = ContactMessage.objects.create(
            name='John Doe',
            email='john@example.com',
            subject='Test Subject',
            message='Test message content',
        )
        assert message.id is not None
        assert message.name == 'John Doe'
        assert message.created_at is not None

    def test_contact_message_str(self):
        """Test contact message string representation."""
        message = ContactMessage.objects.create(
            name='John Doe',
            email='john@example.com',
            subject='Test Subject',
            message='Test message content',
        )
        assert str(message) == 'John Doe - Test Subject'

    def test_contact_messages_ordered_by_created_at(self):
        """Test contacts are ordered by creation date descending."""
        msg1 = ContactMessage.objects.create(
            name='User 1', email='user1@example.com', subject='First', message='First message'
        )
        msg2 = ContactMessage.objects.create(
            name='User 2', email='user2@example.com', subject='Second', message='Second message'
        )

        messages = list(ContactMessage.objects.all())
        assert messages[0].id == msg2.id  # Most recent first
        assert messages[1].id == msg1.id


@pytest.mark.django_db
class TestUserModel:
    """Tests for User model integration."""

    def test_create_user(self):
        """Test creating a user."""
        user = User.objects.create_user(
            username='test@example.com',
            email='test@example.com',
            password='testpass123',
        )
        assert user.id is not None
        assert user.check_password('testpass123')

    def test_user_email_uniqueness(self):
        """Test user email should be unique (via username)."""
        User.objects.create_user(
            username='test@example.com',
            email='test@example.com',
            password='testpass123',
        )
        # Try to create another with same email
        with pytest.raises(Exception):
            User.objects.create_user(
                username='test@example.com',
                email='test@example.com',
                password='otherpass123',
            )

    def test_user_password_hashing(self):
        """Test user password is hashed and not stored in plaintext."""
        user = User.objects.create_user(
            username='test@example.com',
            email='test@example.com',
            password='plaintext123',
        )
        assert 'plaintext123' not in user.password
        assert user.check_password('plaintext123')
