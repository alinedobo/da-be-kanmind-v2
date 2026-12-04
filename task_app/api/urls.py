from django.urls import path
from .views import TasksAssignedToMe, TasksForMyReview, CreateTaskView, TaskCommentsView, IndividualTaskView #TasksList

urlpatterns = [
    # path('all/', TasksList.as_view() , name='task-list'),
    path('', CreateTaskView.as_view() , name='create-task'),
    path('assigned-to-me/', TasksAssignedToMe.as_view(), name='assigned-to-me'),
    path('reviewing/', TasksForMyReview.as_view(), name='for-review'),
    path('<int:task_id>/', IndividualTaskView.as_view(), name='for-review'),
    path('<int:task_id>/comments/', TaskCommentsView.as_view(), name='task-comments'),

]