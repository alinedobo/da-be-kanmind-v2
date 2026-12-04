from django.db import models
from django.db.models import SET_NULL, CASCADE
from django.contrib.auth.models import User
from boards_app.models import Board

class Task(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(max_length=500)
    board = models.ForeignKey(Board, on_delete=models.CASCADE, related_name='tasks')
    assignee = models.ForeignKey(
        User, 
        related_name='assigned_to', 
        on_delete=models.SET_NULL,
        blank=True,
        null=True)
    reviewer = models.ForeignKey(
        User, 
        related_name='reviewing', 
        on_delete=models.SET_NULL,
        blank=True,
        null=True)
    due_date = models.DateField(blank=True, null=True)
    created_by = models.ForeignKey(
        User, 
        related_name='tasks_created',
        null=True, 
        on_delete=models.SET_NULL)

    def get_board(self):
        return self.board
    
    class Status(models.TextChoices):
        TODO = 'to-do', 'To-do'
        IN_PROGRESS = 'in-progress', 'In-progress'
        REVIEW = 'review', 'Review'
        DONE = 'done', 'Done'
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.TODO,
        )

    class Priority(models.TextChoices):
        LOW = 'low', 'Low'
        MEDIUM = 'medium', 'Medium'
        HIGH = 'high', 'High'
    priority = models.CharField(
        max_length=10,
        choices=Priority.choices,
        default=Priority.LOW
    )


class Comment(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(User, 
            related_name='comments_written',
            null=True, 
            on_delete=models.SET_NULL)
    content = models.TextField(max_length=300)
    task = models.ForeignKey(Task,
                            related_name='comments',
                            on_delete=models.CASCADE)

    def get_board(self):
        return self.task.get_board()