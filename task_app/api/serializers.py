from django.contrib.auth.models import User
from rest_framework import serializers

from task_app.models import Comment, Task
from user_auth_app.api.serializers import UserSerializer


class TaskSerializer(serializers.ModelSerializer):
    """
    Base serializer for the task objects. Contains fields
    that are provided in the requests, some filled on object
    creation and some calculated fields.
    """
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
        """
        Validates if a user is member of the board before
        being assigned as assignee or reviewer of a task.
        """
        board = attrs['board']
        self.check_membership(board, attrs)
        return attrs

    def get_comments_count(self, obj):
        return obj.comments.count()

    def check_membership(self, board, attrs):
        """
        Checks if a user is member of a specific board
        in order to be assigned as assignee or reviewer.
        """
        assignee = attrs.get('assignee')
        reviewer = attrs.get('reviewer')
        if assignee is not None:
            if not board.members.filter(id=assignee.id).exists():
                raise serializers.ValidationError({
                        'assignee_id':
                        'The assignee must be a member of the board'
                        })
        if reviewer is not None:
            if not board.members.filter(id=reviewer.id).exists():
                raise serializers.ValidationError({
                    'reviewer_id':
                    'The reviewer must be a member of the board'})


class TaskPatchingSerializer(TaskSerializer):
    """
    Serializer that is limited to fields that are part
    of the patch method. Uses the same user validation
    mehtod to if a user is elligibel to be assignee or reviewer.
    """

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
        if 'board' in self.initial_data:
            raise serializers.ValidationError(
                {'board': 'The board of a task cannot be changed.'}
            )
        board = self.instance.board
        self.check_membership(board, attrs)
        return attrs


class BoardTaskSerializer(TaskSerializer):
    """
    Serializer used to display a task on the GET method
    for a board, field 'board' is redundant and therefore removed.
    """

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
    """
    Base serializer for comments. The Author fields is
    filled upon object creation with the user's first-name
    i.e. fullname.
    """
    author = serializers.CharField(
        source='author.first_name',
        read_only=True,
        allow_null=True)

    class Meta:
        model = Comment
        fields = ['id', 'created_at', 'author', 'content']
