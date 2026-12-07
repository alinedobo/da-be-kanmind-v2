from django.contrib.auth.models import User
from rest_framework import serializers

from boards_app.models import Board
from task_app.api.serializers import BoardTaskSerializer
from task_app.models import Task
from user_auth_app.api.serializers import UserSerializer


class BoardSerializer(serializers.ModelSerializer):
    """
    Serializes a board for the list and create endpoints.
    Output contains the list of members as objects
    as well as various stats as calculated fields.
    """
    member_count = serializers.SerializerMethodField()
    owner_id = serializers.IntegerField(read_only=True)
    members = serializers.PrimaryKeyRelatedField(
        many=True, queryset=User.objects.all(), write_only=True)
    ticket_count = serializers.SerializerMethodField()
    tasks_to_do_count = serializers.SerializerMethodField()
    tasks_high_prio_count = serializers.SerializerMethodField()

    class Meta:
        model = Board
        fields = [
            'id',
            'title',
            'member_count',
            'members',
            'ticket_count',
            'tasks_to_do_count',
            'tasks_high_prio_count',
            'owner_id'
                ]

    def get_member_count(self, obj):
        return obj.members.count()

    def get_ticket_count(self, obj):
        return obj.tasks.count()

    def get_tasks_to_do_count(self, obj):
        return obj.tasks.filter(status=Task.Status.TODO).count()

    def get_tasks_high_prio_count(self, obj):
        return obj.tasks.filter(priority=Task.Priority.HIGH).count()


class IndividualBoardSerializer(serializers.ModelSerializer):
    """
    Serializes a board for the individual board view.
    Output contains mode detailed data for the related users.
    """
    tasks = BoardTaskSerializer(many=True, read_only=True)
    members = UserSerializer(many=True, read_only=True)
    owner_id = serializers.IntegerField(read_only=True)

    class Meta:
        model = Board
        fields = [
            'id',
            'title',
            'members',
            'owner_id',
            'tasks'
            ]


class PatchIndividualBoardSerializer(IndividualBoardSerializer):
    """
    Serializes a board for the individual board view.
    Output contains fields that can be patched such as 'member' and 'title'.
    """
    members = serializers.PrimaryKeyRelatedField(
        many=True, queryset=User.objects.all(), write_only=True)
    members_data = UserSerializer(source='members', read_only=True, many=True)
    owner_data = UserSerializer(source='owner', read_only=True)

    class Meta:
        model = Board
        fields = [
            'id',
            'title',
            'owner_data',
            'members_data',
            'members'
            ]
