"""
Tests for contact message flows.
"""
import pytest
from django.contrib.auth.models import User
from rest_framework.test import APIClient

from web.models import ContactMessage


@pytest.fixture
def api_client():
    """Fixture for REST API client."""
    return APIClient()


@pytest.fixture
def contact_data():
    """Fixture for contact form data."""
    return {
        'name': 'John Doe',
        'email': 'john@example.com',
        'subject': 'Great website!',
        'message': 'I love the Real Madrid history showcase.',
    }


@pytest.mark.django_db
class TestContactForm:
    """Tests for contact form submission."""

    def test_contact_submission_valid(self, api_client, contact_data):
        """Test successful contact form submission."""
        response = api_client.post('/api/contact/', contact_data, format='json')
        assert response.status_code == 201
        assert ContactMessage.objects.count() == 1
        assert ContactMessage.objects.first().name == contact_data['name']

    def test_contact_submission_missing_field(self, api_client, contact_data):
        """Test contact submission fails with missing field."""
        del contact_data['message']
        response = api_client.post('/api/contact/', contact_data, format='json')
        assert response.status_code == 400

    def test_contact_submission_invalid_email(self, api_client, contact_data):
        """Test contact submission fails with invalid email."""
        contact_data['email'] = 'not-a-valid-email'
        response = api_client.post('/api/contact/', contact_data, format='json')
        assert response.status_code == 400

    def test_multiple_contacts_created(self, api_client, contact_data):
        """Test multiple contact submissions are stored."""
        for i in range(3):
            contact_data['email'] = f'user{i}@example.com'
            response = api_client.post('/api/contact/', contact_data, format='json')
            assert response.status_code == 201

        assert ContactMessage.objects.count() == 3

    def test_contact_html_form_submission(self, client, contact_data):
        """Test contact form submission through HTML."""
        contact_data['privacyPolicy'] = 'on'
        response = client.post('/contact.html', contact_data, follow=True)
        assert response.status_code == 200
        assert ContactMessage.objects.count() == 1

    def test_contact_list_requires_staff(self, api_client):
        """Test only staff can list contacts."""
        response = api_client.get('/api/contact/')
        assert response.status_code == 403

    def test_contact_list_staff_access(self, api_client):
        """Test staff can list contacts."""
        # Create a staff user
        staff_user = User.objects.create_user(
            username='staff@example.com',
            email='staff@example.com',
            password='staffpass123',
            is_staff=True,
        )
        api_client.force_authenticate(user=staff_user)

        # Create some contacts
        ContactMessage.objects.create(
            name='User 1',
            email='user1@example.com',
            subject='Test 1',
            message='Message 1',
        )

        response = api_client.get('/api/contact/')
        assert response.status_code == 200

    def test_contact_delete_requires_superuser(self, api_client, contact_data):
        """Test only superusers can delete contacts."""
        # Create a contact
        api_client.post('/api/contact/', contact_data, format='json')
        contact_id = ContactMessage.objects.first().id

        # Try to delete as anonymous user
        response = api_client.delete(f'/api/contact/{contact_id}/')
        assert response.status_code == 403

    def test_contact_message_stored_correctly(self, api_client, contact_data):
        """Test contact message is stored with correct data."""
        api_client.post('/api/contact/', contact_data, format='json')
        contact = ContactMessage.objects.first()

        assert contact.name == contact_data['name']
        assert contact.email == contact_data['email']
        assert contact.subject == contact_data['subject']
        assert contact.message == contact_data['message']
        assert contact.created_at is not None
