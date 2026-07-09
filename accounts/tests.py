from django.test import TestCase
from .models import CustomUser

class AccountsTests(TestCase):
    def test_create_user(self):
        user = CustomUser.objects.create_user(
            username='johndoe', 
            password='secretpassword123',
            email='john@example.com',
            role='GUEST'
        )
        self.assertEqual(user.username, 'johndoe')
        self.assertEqual(user.role, 'GUEST')
        self.assertIsNotNone(user.profile)
        self.assertFalse(user.is_admin())

    def test_create_superuser(self):
        admin = CustomUser.objects.create_superuser(
            username='admin',
            password='adminpassword',
            email='admin@example.com'
        )
        self.assertEqual(admin.role, 'GUEST') # default
        admin.role = 'ADMIN'
        admin.save()
        self.assertTrue(admin.is_admin())
        self.assertTrue(admin.is_manager())
