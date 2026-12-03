from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsOwnerOrMember(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method == 'DELETE':
            return request.user == obj.owner # or request.user.is_superuser
        else:
            is_user_owner = request.user == obj.owner
            is_user_member = obj.members.filter(id=request.user.id).exists()
            return is_user_owner or is_user_member