from django.urls import path

from .views import BoardsList, IndividualBoard


urlpatterns = [
    path('', BoardsList.as_view(), name='board-list'),
    path('<int:pk>/', IndividualBoard.as_view(), name="individual-board")
]
