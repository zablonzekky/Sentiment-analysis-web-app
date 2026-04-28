"""Shared permission classes."""

from rest_framework.permissions import BasePermission


class IsStaffOrReadOnly(BasePermission):
    """Allow writes only for staff users."""

    def has_permission(self, request, view) -> bool:  # type: ignore[override]
        return request.method in {"GET", "HEAD", "OPTIONS"} or bool(request.user and request.user.is_staff)
