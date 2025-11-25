from rest_framework.test import APITestCase
from django.urls import reverse
from rest_framework import status
from django.contrib.auth import get_user_model
from account.models import ResetCode

class AccountTest(APITestCase):
    
    def setUp(self):
        self.register_url = reverse('register', kwargs={'version': 'v1'})
        self.login_url = reverse('login', kwargs={'version': 'v1'})
        self.forgot_password_url = reverse('forgot-password', kwargs={'version': 'v1'})
        self.reset_password_url = reverse('reset-password', kwargs={'version': 'v1'})

        self.user_data = {
            "email": "yawsarfo@gmail.com",
            "full_name": "Yaw Sarfo",
            "password": "admin1234"
        }

        self.user = get_user_model().objects.create_user(
            email=self.user_data['email'],
            full_name=self.user_data['full_name'],
            password=self.user_data['password']
        )

    def test_user_register(self):
        new_user_data = {
            "email": "newuser@gmail.com",
            "full_name": "New User",
            "password": "newpassword123"
        }
        response = self.client.post(self.register_url, new_user_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
    
    def test_user_login(self):
        payload = {
            "email": self.user_data['email'],
            "password": self.user_data['password']
        }
        response = self.client.post(self.login_url, payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_forgot_password(self):
        payload = {'email': self.user_data['email']}
        response = self.client.post(self.forgot_password_url, payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.reset_code = response.data['code']

    def test_reset_password(self):
        reset = ResetCode.objects.create(
            user=self.user,
            code='12345'
        )
        payload = {
            'code': reset.code,
            'new_password': 'newpass123',
            'confirm_password': 'newpass123'
        }
        response = self.client.post(self.reset_password_url, payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password('newpass123'))
