"""Accounts permissions."""

from rest_framework.permissions import BasePermission


class IsSelf(BasePermission):
    """Allow user to access own record only."""

    def has_object_permission(self, request, view, obj) -> bool:  # type: ignore[override]
        return bool(request.user and obj.id == request.user.id)
