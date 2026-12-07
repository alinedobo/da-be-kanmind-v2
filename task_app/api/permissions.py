from django.shortcuts import get_object_or_404
from rest_framework.permissions import BasePermission

from boards_app.models import Board

from ..models import Task


class CanCreateTask(BasePermission):
    """
    Permission that allows only board owners and board members
    to create new tasks on the board.
    """
    def has_permission(self, request, view):
        board_id = request.data.get('board')

        if board_id is None or not str(board_id).isdigit():
            return True

        board = get_object_or_404(Board, pk=board_id)

        is_user_owner = board.owner == request.user
        is_user_member = board.members.filter(
            id=request.user.id).exists()
        return is_user_owner or is_user_member


class CanCommentTask(BasePermission):
    """
    Permission that allows only board owner and members
    to post a comment on the task in the board.
    """
    def has_permission(self, request, view):
        task = get_object_or_404(Task, pk=view.kwargs['task_id'])
        board = task.board

        is_user_owner = board.owner == request.user
        is_user_member = board.members.filter(id=request.user.id).exists()
        return is_user_owner or is_user_member


class IsTaskCreator(BasePermission):
    """
    Permission that restrict the action to only the
    task creator (user saved in created_by).
    """
    def has_permission(self, request, view):
        task = get_object_or_404(Task, pk=view.kwargs['task_id'])
        return task.created_by == request.user


class IsCommentAuthor(BasePermission):
    """
    Permission that restrict the action to only the
    comment author.
    """
    def has_object_permission(self, request, view, obj):
        return obj.author == request.user


class IsTaskBoardOwner(BasePermission):
    """
    Permission that restrict the action to only the
    board owner.
    """
    def has_object_permission(self, request, view, obj):
        return obj.board.owner == request.user


class IsTaskBoardMember(BasePermission):
    """
    Permission that restrict the action to only the
    members of the board.
    """
    def has_object_permission(self, request, view, obj):
        return obj.board.members.filter(id=request.user.id).exists()
