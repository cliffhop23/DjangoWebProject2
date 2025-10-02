"""
This file demonstrates writing tests using the unittest module. These will pass
when you run "manage.py test".
"""

import django
from django.test import TestCase, Client
from django.contrib.auth.models import User

# TODO: Configure your database in settings.py and sync before running tests.

class SessionProtectionMiddlewareTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password')
        self.client = Client()

    def test_session_hijacking_logs_out_user(self):
        # Log in the user with a specific user agent
        login_response = self.client.post('/login/', {'username': 'testuser', 'password': 'password'}, HTTP_USER_AGENT='TestBrowser/1.0')
        self.assertRedirects(login_response, '/')

        # Make a request to confirm the user is logged in with the same user agent
        response = self.client.get('/', HTTP_USER_AGENT='TestBrowser/1.0')
        self.assertTrue(response.context['user'].is_authenticated)

        # Simulate a request from a different IP and User-Agent
        hijack_response = self.client.get('/', REMOTE_ADDR='1.2.3.4', HTTP_USER_AGENT='HijackerBrowser/1.0')

        # Check that the user has been logged out
        self.assertFalse(hijack_response.context['user'].is_authenticated)

class ViewTest(TestCase):
    """Tests for the application views."""

    if django.VERSION[:2] >= (1, 7):
        # Django 1.7 requires an explicit setup() when running tests in PTVS
        @classmethod
        def setUpClass(cls):
            super(ViewTest, cls).setUpClass()
            django.setup()

    def test_home(self):
        """Tests the home page."""
        response = self.client.get('/')
        self.assertContains(response, 'Home Page', 1, 200)

    def test_contact(self):
        """Tests the contact page."""
        response = self.client.get('/contact/')
        self.assertContains(response, 'Contact', 3, 200)

    def test_about(self):
        """Tests the about page."""
        response = self.client.get('/about/')
        self.assertContains(response, 'About', 3, 200)
