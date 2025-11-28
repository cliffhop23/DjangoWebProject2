from django.test import TestCase
from django.urls import reverse

class PhishingDetectorTest(TestCase):
    """Tests for the phishing detector feature."""

    def test_phishing_detector_get(self):
        """Tests the phishing detector page loads correctly."""
        response = self.client.get(reverse('phishing_detector'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Phishing Detector')

    def test_phishing_detector_post_safe(self):
        """Tests the phishing detector with a safe URL from the training data."""
        response = self.client.post(reverse('phishing_detector'), {'url': 'google.com'})
        self.assertContains(response, 'This URL appears to be safe.')

    def test_phishing_detector_post_phishing(self):
        """Tests the phishing detector with a phishing URL from the training data."""
        response = self.client.post(reverse('phishing_detector'), {'url': 'login-secure-aol.com'})
        self.assertContains(response, 'Warning: This URL might be a phishing attempt.')
