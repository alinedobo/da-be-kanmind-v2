from rest_framework import generics
from boards_app.models import Board
from .serializers import BoardSerializer
from rest_framework.permissions import AllowAny


class BoardsList(generics.ListCreateAPIView):
    queryset = Board.objects.all()
    serializer_class = BoardSerializer
    permission_classes = [AllowAny]
