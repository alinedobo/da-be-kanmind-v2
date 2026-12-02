from rest_framework import serializers
from task_app.models import Task
from user_auth_app.api.serializers import UserSerializer



class TaskSerializer(serializers.ModelSerializer):
    assignee = UserSerializer(read_only=True)
    reviewer = UserSerializer(read_only=True)
    # created_by = serializers.SerializerMethodField()
    
    class Meta:
        model = Task
        fields = '__all__'