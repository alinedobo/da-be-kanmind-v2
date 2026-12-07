from rest_framework.permissions import BasePermission


class IsBoardOwner(BasePermission):
    """Permission that restrict the action to the board owner."""
    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user


class IsBoardMember(BasePermission):
    """Permission that restrict the action to members of the board."""
    def has_object_permission(self, request, view, obj):
        return obj.members.filter(id=request.user.id).exists()
