
from rest_framework import generics
from task_app.models import Task
from .serializers import TaskSerializer
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.db.models import Count

class TasksList(generics.ListCreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]