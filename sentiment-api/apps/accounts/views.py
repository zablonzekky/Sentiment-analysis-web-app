"""Accounts API views."""

from rest_framework import generics, permissions
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .serializers import RegisterSerializer


class RegisterView(generics.CreateAPIView):
    """Create new user account."""

    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


class LoginView(TokenObtainPairView):
    """Issue JWT token pair."""


class RefreshView(TokenRefreshView):
    """Refresh JWT access token."""
