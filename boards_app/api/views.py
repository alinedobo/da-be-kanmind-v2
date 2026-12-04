from rest_framework import generics
from boards_app.models import Board
from .serializers import BoardSerializer, IndividualBoardSerializer, PatchIndividualBoardSerializer
from .permissions import IsOwnerOrMember
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.db.models import Count, Q
from core.permissions import IsBoardMember, IsBoardOwner


class BoardsList(generics.ListCreateAPIView):
    serializer_class = BoardSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Board.objects.filter(Q(owner=self.request.user) | Q(members=self.request.user)).distinct()
        return queryset

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class IndividualBoard(generics.RetrieveUpdateDestroyAPIView):
    queryset = Board.objects.all()
    serializer_class = IndividualBoardSerializer
    permission_classes = [IsAuthenticated & (IsBoardOwner | IsBoardMember)]
    http_method_names = ['get', 'delete', 'patch']

    def get_serializer_class(self):
        if self.request.method == 'PATCH':
            return PatchIndividualBoardSerializer
        return IndividualBoardSerializer