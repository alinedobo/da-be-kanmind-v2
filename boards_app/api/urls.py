from django.urls import path
from .views import BoardsList

urlpatterns = [
    path('boards/', BoardsList.as_view() , name='board-list'),
]