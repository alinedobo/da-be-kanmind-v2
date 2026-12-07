from django.contrib.auth.models import User
from django.db import models


class Board(models.Model):
    """
    Model for a Kanban board that contains many tasks.
    Every board is created by an owner and is shared with members.
    A board can only be accessed and used by the owner and the members.
    """

    title = models.CharField(max_length=255)
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='boards'
        )
    members = models.ManyToManyField(
        User,
        related_name='board_membership'
        )

    class Meta:
        ordering = ['id']
        verbose_name = 'Board'
        verbose_name_plural = 'Boards'

    def __str__(self):
        return self.title
