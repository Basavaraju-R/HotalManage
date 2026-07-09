from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('ADMIN', 'System Administrator'),
        ('MANAGER', 'Hotel Manager'),
        ('RECEPTIONIST', 'Receptionist'),
        ('CHEF', 'Chef'),
        ('WAITER', 'Waiter'),
        ('GUEST', 'Guest'),
    )
    
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='GUEST')
    phone = models.CharField(max_length=15, blank=True, null=True)

    def is_admin(self):
        return self.role == 'ADMIN' or self.is_superuser

    def is_manager(self):
        return self.role in ['ADMIN', 'MANAGER']

    def is_staff_member(self):
        return self.role in ['ADMIN', 'MANAGER', 'RECEPTIONIST', 'CHEF', 'WAITER']


class UserProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='profile')
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"
