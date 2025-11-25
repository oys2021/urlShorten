import logging
import random
from django.contrib.auth import get_user_model, authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from django.core.mail import send_mail
from account.models import ResetCode,Profile
from config.django.base import env

logger = logging.getLogger(__name__)
User = get_user_model()


class Mail:
    def __init__(self, from_mail=None, to_mail=None):
        self.from_mail = from_mail or env('FROM_MAIL')
        self.to_mail = to_mail

    def sendmail(self, subject, message):
        send_mail(
            subject,
            message,
            self.from_mail,
            [self.to_mail],
            fail_silently=False
        )


class UserService:
    def register_user(self, email, full_name, password):
        user = User.objects.create_user(email=email, full_name=full_name, password=password)
        profile=Profile.objects.create(user=user)
        logger.info("User registered successfully: %s", user.email)
        logger.info("Proile created successfully: %s", profile.memebership_date)
        return user

    def login_user(self, email, password):
        user = authenticate(username=email, password=password)
        if not user:
            logger.warning("Failed login attempt for email: %s", email)
            raise ValueError("Invalid email or password")

        refresh = RefreshToken.for_user(user)
        logger.info("User logged in successfully: %s", user.email)
        return {
            "user": user,
            "refresh": str(refresh),
            "access": str(refresh.access_token)
        }

    def forgot_password(self, email):
        user = User.objects.filter(email=email).first()
        if not user:
            raise ValueError("User with this email does not exist")

        new_code = str(random.randint(10000, 99999))
        reset_code = ResetCode.objects.create(code=new_code, user=user)
        mail = Mail(to_mail=user.email)
        subject = "Password Reset Code"
        message = f"Your password reset code is {new_code}"
        mail.sendmail(subject, message)
        logger.info("Forgot password triggered for %s", user.email)
        return new_code

    def reset_password(self, code, new_password, confirm_password):
        reset_code = ResetCode.objects.filter(code=code).first()
        if not reset_code:
            raise ValueError("Invalid reset code")

        if new_password != confirm_password:
            raise ValueError("Passwords do not match")

        user = reset_code.user
        user.set_password(new_password)
        user.save()
        reset_code.delete()
        logger.info("Password reset successfully for %s", user.email)
        return True

    def logout_user(self):
        logger.info("Logout triggered")
        pass
