from django.urls import path
from .views import TasksList, TasksAssignedToMe

urlpatterns = [
    path('', TasksList.as_view() , name='task-list'),
    path('assigned-to-me/', TasksAssignedToMe.as_view(), name='assigned-to-me'),
]