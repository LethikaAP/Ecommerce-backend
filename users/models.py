from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):

    ROLE_CHOICES = [
        ('ADMIN', 'Admin'),
        ('CUSTOMER', 'Customer'),
    ]

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='CUSTOMER'
    )
class Address(models.Model):
        user = models.ForeignKey(
            User,
            on_delete=models.CASCADE,
            related_name='addresses')
        city = models.CharField(max_length=50)
        country = models.CharField(max_length=50)
        state = models.CharField(max_length=50)
        zip_code = models.CharField(max_length=50)

class LoginActivity(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    login_time = models.DateTimeField(auto_now_add=True)
    logout_time = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.user.username



