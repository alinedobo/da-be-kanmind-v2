from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsOwnerOrMember(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method == 'DELETE':
            return request.user == obj.owner # or request.user.is_superuser
        else:
            return request.user == obj.owner or obj.members.filter(id=request.user.id).exists()