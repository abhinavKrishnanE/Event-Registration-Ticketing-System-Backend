from django.db import models
from django.contrib.auth.models import AbstractUser

from .manager import UserManager


class User(AbstractUser):
    username=None
    email = models.EmailField(unique=True)
    contact_no = models.CharField(max_length=12)
    user_role = models.ForeignKey('UserRole', on_delete=models.SET_NULL, null=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    objects = UserManager()


class UserRole(models.Model):
    name = models.CharField(max_length=30)
    description = models.TextField()