from django.urls import path

from .views import CustomLoginView, EmailCheckView, RegistrationView


urlpatterns = [
    path('api/registration/', RegistrationView.as_view(), name='registration'),
    path('api/login/', CustomLoginView.as_view(), name='login'),
    path('api/email-check/', EmailCheckView.as_view(), name='email-check'),
]
