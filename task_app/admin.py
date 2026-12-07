from django.contrib import admin

from task_app.models import Comment, Task


class TaskAdmin(admin.ModelAdmin):
    """Model to display tasks in the admin panel."""
    list_display = ['title', 'assignee', 'reviewer']


class CommentAdmin(admin.ModelAdmin):
    """Model to display comments in the admin panel."""
    list_display = ['author', 'created_at']


admin.site.register(Task, TaskAdmin)
admin.site.register(Comment, CommentAdmin)
