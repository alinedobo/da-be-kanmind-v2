from django.contrib.auth.models import User
from django.db import models

from boards_app.models import Board


class Task(models.Model):
    """
    Model for the tasks objects containing all the fields saved in the DB.
    Does not contain any of the calculated fields like "comments_count".
    created_by is generated automatically upon creation and is only used
    for permission checks.
    """
    title = models.CharField(max_length=255)
    description = models.TextField(max_length=500)
    board = models.ForeignKey(Board,
                            on_delete=models.CASCADE,
                            related_name='tasks')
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

    class Meta:
        ordering = ['id']
        verbose_name = 'Task'
        verbose_name_plural = 'Tasks'

    def __str__(self):
        return self.title


class Comment(models.Model):
    """
    Model for the comments objects containing all the fields saved in the DB.
    created_at, author and task are generated automatically upon creation.
    """
    created_at = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(User, 
            related_name='comments_written',
            null=True, 
            on_delete=models.SET_NULL)
    content = models.TextField(max_length=300)
    task = models.ForeignKey(Task,
                            related_name='comments',
                            on_delete=models.CASCADE)

    class Meta:
        ordering = ['created_at']
        verbose_name = 'Comment'
        verbose_name_plural = 'Comments'
    
    def __str__(self):
        return self.content[:30]