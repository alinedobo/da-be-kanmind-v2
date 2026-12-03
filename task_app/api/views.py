
from rest_framework import generics
from task_app.models import Task
from .serializers import TaskSerializer
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.db.models import Count
from .permissions import CanCreateTask

# class TasksList(generics.ListAPIView):
#     queryset = Task.objects.all()
#     serializer_class = TaskSerializer
#     permission_classes = [IsAuthenticated]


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