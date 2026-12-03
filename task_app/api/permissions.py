from django.shortcuts import get_object_or_404
from rest_framework.permissions import BasePermission
from boards_app.models import Board

class CanCreateTask(BasePermission):
    def has_permission(self, request, view):
        board_id = request.data.get('board')

        if board_id is None or not str(board_id).isdigit():
            return True
        
        board = get_object_or_404(Board, pk=board_id)

        is_user_owner = board.owner == request.user
        is_user_member = board.members.filter(id=request.user.id).exists()
        return is_user_owner or is_user_member