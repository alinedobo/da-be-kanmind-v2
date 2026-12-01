
from rest_framework import serializers
from boards_app.models import Board

class BoardSerializer(serializers.ModelSerializer):
    member_count = serializers.IntegerField(read_only=True)
    owner_id = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = Board
        fields = ['id', 'title', 'member_count', 'owner_id']

    # def get_member_count(self, obj):
    #     return obj.members.count()