from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework import serializers


class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    repeated_password = serializers.CharField(write_only=True)
    fullname = serializers.CharField(source='first_name', required=True)
    email = serializers.EmailField(allow_blank=False)

    class Meta:
        model = User
        fields = [
            'id',
            'fullname',
            'email',
            'password',
            'repeated_password'
            ]
        extra_kwargs = {
            'password': {
                'write_only': True
            }
        }

    def validate(self, data):
        if data['password'] != data['repeated_password']:
            raise serializers.ValidationError(
                {"password": "Passwords do not match."}
                )
        return data

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError('Email already exists.')
        return value

    def save(self):
        pw = self.validated_data['password']

        account = User(
            email=self.validated_data['email'],
            first_name=self.validated_data['first_name'],
            username=self.validated_data['email'],
            )
        account.set_password(pw)
        account.save()
        return account


class EmailQuerySerializer(serializers.Serializer):
    email = serializers.EmailField(allow_blank=False)


class CheckUserByEmailSerializer(UserSerializer):

    class Meta:
        model = User
        fields = [
            'id',
            'email',
            'fullname'
            ]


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

        user = authenticate(
            request=self.context.get('request'),
            username=email, password=password)
        if not user:
            msg = ('Unable to log in with provided credentials.')
            raise serializers.ValidationError(msg, code='authorization')

        attrs['user'] = user
        return attrs
