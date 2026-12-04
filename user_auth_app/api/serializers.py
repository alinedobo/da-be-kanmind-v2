from django.contrib.auth.models import User
from rest_framework import serializers
from rest_framework.authtoken.models import Token
from rest_framework.authtoken.serializers import AuthTokenSerializer
from django.contrib.auth import authenticate

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    repeated_password = serializers.CharField(write_only=True)
    fullname = serializers.CharField(source='first_name', required=True)

    class Meta:
        model = User
        fields = ['id', 'fullname', 'email', 'password', 'repeated_password']
        extra_kwargs = {
            'password': {
                'write_only': True
            },
            'email': {
                'required': True
            }
        }

    def validate(self, data):
        if data['password'] != data['repeated_password']:
            raise serializers.ValidationError({"password": "Passwords do not match."})
        return data

    def save(self):
        pw = self.validated_data['password']
        repeated_pw = self.validated_data['repeated_password']

        if pw != repeated_pw:
            raise serializers.ValidationError({'error': "passwords don't match"})

        if User.objects.filter(email=self.validated_data['email']).exists():
            raise serializers.ValidationError('email already exists')

        account = User(
            email=self.validated_data['email'], 
            first_name=self.validated_data['first_name'],
            username= self.validated_data['email'],
            password=self.validated_data['password']
            )
        account.set_password(pw)
        account.save()
        return account



class CheckUserByEmailSerializer(UserSerializer):
    class Meta:
        model = User
        fields = ['id', 'email', 'fullname']



class CustomLoginSerializer(serializers.Serializer):
    email = serializers.EmailField(
        label="Email"
    )
    password = serializers.CharField(
            label=("Password"),
            style={'input_type': 'password'},
            trim_whitespace=False,
            write_only=True
        )
    token = serializers.CharField(
            label=("Token"),
            read_only=True
        )

    def validate(self, attrs):
        email = attrs.get('email')
        password = attrs.get('password')
    
        if email and password:
            user = authenticate(request=self.context.get('request'),
                                username=email, password=password)
    
                # The authenticate call simply returns None for is_active=False
                # users. (Assuming the default ModelBackend authentication
                # backend.)
            if not user:
                msg = ('Unable to log in with provided credentials.')
                raise serializers.ValidationError(msg, code='authorization')
        
        else:
            msg = ('Must include "email" and "password".')
            raise serializers.ValidationError(msg, code='authorization')
        
        attrs['user'] = user
        return attrs