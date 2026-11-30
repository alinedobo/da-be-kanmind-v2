from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import UserSerializer, CustomLoginSerializer
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.authtoken.models import Token


class RegistrationView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = UserSerializer(data=request.data)

        data = {}
        if serializer.is_valid():
            saved_account = serializer.save()
            token, created = Token.objects.get_or_create(user=saved_account)
            data = {
                'token': token.key,
                'fullname': saved_account.first_name,
                'email': saved_account.email,
                'user_id': saved_account.id,
                'username': saved_account.username
                }
            return Response(data, status=status.HTTP_201_CREATED)
        
        else:
            data=serializer.errors
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# DOES NOT WORK YET
# https://www.jpmeyer.dev/blog/custom-user-models-in-django-rest-framework
# https://forum.djangoproject.com/t/how-to-change-the-default-username-to-email-in-drf-obtain-token-login/15383
# https://dev.to/chokshiroshan/how-to-use-email-as-username-for-django-authentication-8if



class CustomLoginView(ObtainAuthToken):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = CustomLoginSerializer(data=request.data, context={'request': request})

        data = {}

        if serializer.is_valid():
            user = serializer.validated_data['user']
            token, created = Token.objects.get_or_create(user=user)
            data = {
                'token': token.key,
                'fullname': user.first_name,
                'email': user.email,
                'user_id': user.id
            }
            return Response(data)

        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)













# class LogoutView(APIView):
#     permission_classes = [IsAuthenticated]

#     def post(self, request):
#         request.user.auth_token.delete()  # Token löschen
#         return Response({"detail": "Logout erfolgreich. Token wurde gelöscht."}, status=status.HTTP_200_OK)