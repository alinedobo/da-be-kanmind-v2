from rest_framework import generics
from boards_app.models import Board
from .serializers import BoardSerializer
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.db.models import Count, Q


class BoardsList(generics.ListCreateAPIView):
    serializer_class = BoardSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Board.objects.filter(Q(owner=self.request.user) | Q(members=self.request.user)).distinct()
        return queryset

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)