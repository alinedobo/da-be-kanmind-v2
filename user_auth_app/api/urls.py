from django.urls import path
from .views import RegistrationView #, LogoutView
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path('api/registration/', RegistrationView.as_view(), name='registration'),
    path('api/login/', obtain_auth_token, name='login'),
    # path('api/logout/', LogoutView.as_view(), name='logout'),
]