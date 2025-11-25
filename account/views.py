from rest_framework.generics import CreateAPIView,GenericAPIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from account.serializers import RegisterSerializer, LoginSerializer,ForgotPasswordSerializer, ResetPasswordSerializer
import logging
logger= logging.getLogger("account")



class RegisterView(CreateAPIView):
    permission_classes = [AllowAny]
    serializer_class = RegisterSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()  

        return Response(
            {
                "status": 201,
                "message": "User created successfully",
                "data": serializer.to_representation(user)
            },
            status=status.HTTP_201_CREATED
        )


class LoginView(CreateAPIView):
    permission_classes = [AllowAny]
    serializer_class = LoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data

        return Response(
            {
                "status": 200,
                "message": "User authenticated successfully",
                "data": {
                    "user": {
                        "id": data["user"].id,
                        "email": data["user"].email,
                        "full_name": data["user"].full_name
                    },
                    "refresh": data["refresh"],
                    "access": data["access"]
                }
            },
            status=status.HTTP_200_OK
        )


class ForgotPasswordView(GenericAPIView):
    permission_classes = [AllowAny]
    serializer_class = ForgotPasswordSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        code = serializer.save()
        return Response(
            {
                "status": 200,
                "message": "Password reset code sent successfully",
                "code": code
            },
            status=status.HTTP_200_OK
        )


class ResetPasswordView(GenericAPIView):
    permission_classes = [AllowAny]
    serializer_class = ResetPasswordSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {
                "status": 200,
                "message": "Password reset successfully"
            },
            status=status.HTTP_200_OK
        )