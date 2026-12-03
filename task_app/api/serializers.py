from rest_framework import serializers
from task_app.models import Task
from django.contrib.auth.models import User
from user_auth_app.api.serializers import UserSerializer

class TaskSerializer(serializers.ModelSerializer):
    assignee = UserSerializer(read_only=True)
    assignee_id = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), write_only=True, source='assignee', required=False, allow_null=True)
    reviewer = UserSerializer(read_only=True)
    reviewer_id = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), write_only=True, source='reviewer', required=False, allow_null=True)
    
    class Meta:
        model = Task
        fields = [
            'id', 
            'board',
            'title',
            'description',
            'status',
            'priority',
            'assignee', 
            'assignee_id',
            'reviewer',
            'reviewer_id',
            'due_date'
            ]

class BoardTaskSerializer(TaskSerializer):
    
    class Meta:
        model = Task
        fields = [
            'id', 
            'title',
            'description',
            'status',
            'priority',
            'assignee', 
            'reviewer',
            'due_date'
            ]