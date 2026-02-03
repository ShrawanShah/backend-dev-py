from django.test import TestCase
from django.contrib.auth.models import User
from .models import ShortURL

class ShortURLTest(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='pass1234'
        )

    def test_short_url_creation(self):
        url = ShortURL.objects.create(
            user=self.user,
            original_url='https://google.com',
            short_code='abc123'
        )
        self.assertEqual(url.click_count, 0)
