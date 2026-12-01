from rest_framework import generics
from boards_app.models import Board
from .serializers import BoardSerializer
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.db.models import Count


class BoardsList(generics.ListCreateAPIView):
    queryset = Board.objects.all()
    #.annotate(member_count=Count('members'))
    serializer_class = BoardSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)