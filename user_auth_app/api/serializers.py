from django.contrib.auth.models import User
from rest_framework import serializers
from rest_framework.authtoken.models import Token

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    repeated_password = serializers.CharField(write_only=True)
    fullname = serializers.CharField(required=True)


    class Meta:
        model = User
        fields = ['id', 'fullname', 'email', 'password', 'repeated_password']
        extra_kwargs = {
            'password': {
                'write_only': True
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
            username=self.validated_data['email'],
            first_name=self.validated_data['fullname'],
            password=self.validated_data['password']
            )
        
        account.set_password(pw)
        account.save()

        return account





    def create(self, validated_data):
        validated_data.pop('repeated_password')

        user = User.objects.create_user(
            username=validated_data['email'],
            email=validated_data['email'],
            password=validated_data['password'], 
            first_name=validated_data['fullname']
        )

        Token.objects.create(user=user)

        return user