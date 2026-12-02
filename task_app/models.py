from django.db import models
from django.contrib.auth.models import User
from boards_app.models import Board

# Create your models here.
class Task(models.Model):
    title = models.CharField(max_length=255)
    board = models.ForeignKey(Board, on_delete=models.CASCADE, related_name='tasks')