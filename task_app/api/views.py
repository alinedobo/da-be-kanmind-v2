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
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated & CanCreateTask]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class TasksAssignedToMe(generics.ListAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return user.assigned_to.all()


class TasksForMyReview(generics.ListAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return user.reviewing.all()


class TaskCommentsView(generics.ListCreateAPIView):
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated & CanCommentTask]

    def get_queryset(self):
        task = get_object_or_404(Task, pk=self.kwargs['task_id'])
        return task.comments.order_by('created_at')

    def perform_create(self, serializer):
        task = get_object_or_404(Task, pk=self.kwargs['task_id'])
        serializer.save(author=self.request.user, task=task)


class IndividualTaskView(generics.RetrieveUpdateDestroyAPIView):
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
    lookup_url_kwarg = 'comment_id'
    serializer_class = CommentSerializer

    def get_queryset(self):
        task = get_object_or_404(Task, pk=self.kwargs['task_id'])
        return task.comments.all()

    def get_permissions(self):
        if self.request.method == 'DELETE':
            return [(IsAuthenticated & IsCommentAuthor)()]
        return super().get_permissions()
