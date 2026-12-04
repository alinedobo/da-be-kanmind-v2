from django.contrib.auth.models import User
from rest_framework import serializers

from task_app.models import Task, Comment
from user_auth_app.api.serializers import UserSerializer


class TaskSerializer(serializers.ModelSerializer):
    assignee = UserSerializer(read_only=True)
    assignee_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        write_only=True,
        source='assignee',
        required=False,
        allow_null=True)
    reviewer = UserSerializer(read_only=True)
    reviewer_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        write_only=True,
        source='reviewer',
        required=False,
        allow_null=True)
    comments_count = serializers.SerializerMethodField()
    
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
            'due_date',
            'comments_count'
            ]

    def validate(self, attrs):
        board = attrs['board']
        self.check_membership(board, attrs)
        return attrs

    def get_comments_count(self, obj):
        return obj.comments.count()

    def check_membership(self, board, attrs):
        assignee = attrs.get('assignee')
        reviewer = attrs.get('reviewer')
        if assignee is not None and not board.members.filter(id=assignee.id).exists():
            raise serializers.ValidationError(
                {'assignee_id': 'The assignee must be a member of the board'}
                )
        if reviewer is not None and not board.members.filter(id=reviewer.id).exists():
            raise serializers.ValidationError(
                {'reviewer_id': 'The reviewer must be a member of the board'}
                )


class TaskPatchingSerializer(TaskSerializer):
    class Meta:
        model = Task
        fields = [
            'id',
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
    
    def validate(self, attrs):
        board = self.instance.board
        self.check_membership(board, attrs)
        return attrs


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
            'due_date',
            'comments_count'
            ]


class CommentSerializer(serializers.ModelSerializer):
    author = serializers.CharField(
        source='author.first_name',
        read_only=True,
        allow_null=True)

    class Meta:
        model = Comment
        fields = ['id', 'created_at', 'author', 'content']