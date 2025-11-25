from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from django.contrib.auth import get_user_model
from shortener.models import ShortURL



class ShortLinkTest(APITestCase):
    def setUp(self):
        self.shortlink_url = reverse('shorten', kwargs={'version': 'v1'})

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
        
        # self.short_url=ShortURL.objects.create(
        #     user=self.user,
        #     long_url="https://app.masteringbackend.com/projects",
        #     short_key="YawSarfo21",
        #     link_type="Public Link"
        # )

        self.shortlink={
            "long_url":"https://app.masteringbackend.com/projects",
            "short_key":"YawSarfo21",
            "link_type":"Public Link"
        }

    
    def test_create_shortlink(self):
        self.client.force_authenticate(user=self.user)
        response= self.client.post(self.shortlink_url,self.shortlink,format='json')
        print(f"{response.status_code} -- {response.data}")
        self.assertEqual(response.status_code , status.HTTP_201_CREATED)

        # def test_get_shortlink(self):
        #     self.client.force_authenticate(user=self.user)
        #     response= self.client.get(self.shortlink_url)
        #     print(f"{response.status_code} -- {response.data}")
        #     self.assertEqual(response.status_code , status.HTTP_200_CREATED)
        
        
    