from django.urls import path
from .views import TasksList, TasksAssignedToMe, TasksForMyReview

urlpatterns = [
    path('', TasksList.as_view() , name='task-list'),
    path('assigned-to-me/', TasksAssignedToMe.as_view(), name='assigned-to-me'),
    path('reviewing/', TasksForMyReview.as_view(), name='for-review'),
]