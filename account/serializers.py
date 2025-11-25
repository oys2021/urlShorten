from rest_framework import serializers
from account.services  import UserService
from account.models import *

user_service = UserService()

class RegisterSerializer(serializers.Serializer):
    email = serializers.EmailField()
    full_name = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def create(self, validated_data):
        return user_service.register_user(**validated_data)

    def to_representation(self, instance):
        return {
            "id": instance.id,
            "email": instance.email,
            "full_name": instance.full_name
        }
    

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, validated_data):
        try:
            return user_service.login_user(**validated_data)
        except ValueError as e:
            raise serializers.ValidationError(str(e))
        
        
class ForgotPasswordSerializer(serializers.Serializer):
    email = serializers.EmailField()

    def save(self):
        service = UserService()
        return service.forgot_password(self.validated_data['email'])


class ResetPasswordSerializer(serializers.Serializer):
    code = serializers.CharField(max_length=5)
    new_password = serializers.CharField(write_only=True)
    confirm_password = serializers.CharField(write_only=True)

    def save(self):
        service = UserService()
        return service.reset_password(
            code=self.validated_data['code'],
            new_password=self.validated_data['new_password'],
            confirm_password=self.validated_data['confirm_password']
        )






    
    
