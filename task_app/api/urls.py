from django.urls import path

from .views import (
    CreateTaskView, IndividualComment, IndividualTaskView,
    TaskCommentsView, TasksAssignedToMe, TasksForMyReview
)


urlpatterns = [
    path(
        '',
        CreateTaskView.as_view(),
        name='create-task'
        ),
    path(
        'assigned-to-me/',
        TasksAssignedToMe.as_view(),
        name='assigned-to-me'
        ),
    path(
        'reviewing/',
        TasksForMyReview.as_view(),
        name='for-review'
        ),
    path(
        '<int:task_id>/',
        IndividualTaskView.as_view(),
        name='individual-task'
        ),
    path(
        '<int:task_id>/comments/',
        TaskCommentsView.as_view(),
        name='task-comments'
        ),
    path(
        '<int:task_id>/comments/<int:comment_id>/',
        IndividualComment.as_view(),
        name='individual-comment'
        ),
]
