from rest_framework.permissions import BasePermission


class IsBoardOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.get_board().owner == request.user


class IsBoardMember(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.get_board().members.filter(id=request.user.id).exists()