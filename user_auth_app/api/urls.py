from django.urls import path
from .views import RegistrationView, CustomLoginView, EmailCheckView
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path('api/registration/', RegistrationView.as_view(), name='registration'),
    path('api/login/', CustomLoginView.as_view(), name='login'),
    path('api/email-check/', EmailCheckView.as_view(), name='email-check'),
    # path('api/logout/', LogoutView.as_view(), name='logout'),
]