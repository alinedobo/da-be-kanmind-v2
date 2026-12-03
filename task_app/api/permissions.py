from django.shortcuts import get_object_or_404
from rest_framework.permissions import BasePermission
from boards_app.models import Board

class CanCreateTask(BasePermission):
    def has_permission(self, request, view):
        board_id = request.data.get('board')
        board = get_object_or_404(Board, pk=board_id)
        return board.owner == request.user