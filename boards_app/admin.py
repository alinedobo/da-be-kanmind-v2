from django.contrib import admin

from boards_app.models import Board


class BoardAdmin(admin.ModelAdmin):
    """Model to show title and owner of the boards in the Admin panel"""
    list_display = ['title', 'owner']


admin.site.register(Board, BoardAdmin)
