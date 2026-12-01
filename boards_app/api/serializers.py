from rest_framework import serializers
from boards_app.models import Board
from django.contrib.auth.models import User
from user_auth_app.api.serializers import UserSerializer

class BoardSerializer(serializers.ModelSerializer):
    member_count = serializers.SerializerMethodField()
    owner_id = serializers.IntegerField(read_only=True)
    members = serializers.PrimaryKeyRelatedField(many=True, queryset=User.objects.all(), write_only=True)
    
    class Meta:
        model = Board
        fields = ['id', 'title', 'member_count', 'owner_id', 'members']

    def get_member_count(self, obj):
        return obj.members.count()