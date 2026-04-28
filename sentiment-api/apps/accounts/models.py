"""Accounts app models."""

from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """Project custom user model."""

    class Meta:
        verbose_name = "User"
        verbose_name_plural = "Users"
