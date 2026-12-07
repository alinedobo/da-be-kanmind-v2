from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from task_app.models import Task

from .permissions import (
    CanCommentTask, CanCreateTask, IsCommentAuthor, IsTaskBoardMember,
    IsTaskBoardOwner, IsTaskCreator
)
from .serializers import (
    CommentSerializer, TaskPatchingSerializer, TaskSerializer
)


class CreateTaskView(generics.CreateAPIView):
    """View for the POST method to create a new task."""
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated & CanCreateTask]

    def perform_create(self, serializer):
        """Logged-in user is saved as task creator for permission checks."""
        serializer.save(created_by=self.request.user)


class TasksAssignedToMe(generics.ListAPIView):
    """
    List view that show the filter query of
    all tasks assigned to the logged-in user.
    """
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """Query to filter all tasks assigned to logged-in user."""
        user = self.request.user
        return user.assigned_to.all()


class TasksForMyReview(generics.ListAPIView):
    """
    List view that show the filter query of
    all tasks assigned to the logged-in user for review.
    """
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """
        Query to filter all tasks assigned for review
        to the logged-in user.
        """
        user = self.request.user
        return user.reviewing.all()


class TaskCommentsView(generics.ListCreateAPIView):
    """
    View that show the list of all comments related to a task.
    This view also allows posting of a new comment on said task.
    """
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated & CanCommentTask]

    def get_queryset(self):
        """
        Filters all comments related to a tasks
        and shows them chronologically."""
        task = get_object_or_404(Task, pk=self.kwargs['task_id'])
        return task.comments.order_by('created_at')

    def perform_create(self, serializer):
        """Saves the logged-in user as author upon comment creation."""
        task = get_object_or_404(Task, pk=self.kwargs['task_id'])
        serializer.save(author=self.request.user, task=task)


class IndividualTaskView(generics.RetrieveUpdateDestroyAPIView):
    """
    View for an individual tasks based on the task_id in the url.
    Serializer and permissions are the request method.
    """
    lookup_url_kwarg = 'task_id'
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    http_method_names = ['delete', 'patch']

    def get_serializer_class(self):
        if self.request.method == 'PATCH':
            return TaskPatchingSerializer
        return TaskSerializer

    def get_permissions(self):
        if self.request.method == 'PATCH':
            return [(IsAuthenticated & IsTaskBoardMember)()]
        if self.request.method == 'DELETE':
            return [(IsAuthenticated & (IsTaskCreator | IsTaskBoardOwner))()]
        return [IsAuthenticated()]


class IndividualComment(generics.DestroyAPIView):
    """View that display a single comment based on the
    id of the task it's related too and its own comment_id.
    Delete request can only be performed by the comment author.
    """
    lookup_url_kwarg = 'comment_id'
    serializer_class = CommentSerializer

    def get_queryset(self):
        task = get_object_or_404(Task, pk=self.kwargs['task_id'])
        return task.comments.all()

    def get_permissions(self):
        if self.request.method == 'DELETE':
            return [(IsAuthenticated & IsCommentAuthor)()]
        return super().get_permissions()
