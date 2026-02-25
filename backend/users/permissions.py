"""
Permissions par rôle : Admin, Staff, Client.
"""
from rest_framework import permissions


class IsAdmin(permissions.BasePermission):
    """Accès réservé aux administrateurs."""

    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_admin_role


class IsStaff(permissions.BasePermission):
    """Accès admin ou personnel."""

    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_staff_role


class IsClient(permissions.BasePermission):
    """Accès client uniquement."""

    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_client


class IsOwnerOrStaff(permissions.BasePermission):
    """Accès propriétaire de la ressource ou staff."""

    def has_object_permission(self, request, view, obj):
        if request.user.is_staff_role:
            return True
        # Objet avec attribut user
        owner = getattr(obj, "user", None) or getattr(obj, "client", None)
        return owner == request.user
