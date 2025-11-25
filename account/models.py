from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django_prometheus.models import ExportModelOperationsMixin
from django.contrib.auth import get_user_model

# use prometheus to monitor models
# class Dog(ExportModelOperationsMixin('dog'), models.Model):
#     name = models.CharField(max_length=100, unique=True)
#     breed = models.CharField(max_length=100, blank=True, null=True)
#     age = models.PositiveIntegerField(blank=True, null=True)

class CustomUserManager(BaseUserManager):
    def create_user(self, email, full_name, password=None, **extra_fields):
        if not email:
            raise ValueError("Users must have an email address")
        email = self.normalize_email(email)
        user = self.model(email=email, full_name=full_name, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, full_name, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        return self.create_user(email, full_name, password, **extra_fields)


    
class CustomUser(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['full_name']

    objects = CustomUserManager()

    def __str__(self):
        return self.email
    

class ResetCode(models.Model):
    code = models.CharField(max_length=5)
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.code
    
class Profile(models.Model):
    user=models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    memebership_date=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.memebership_date

