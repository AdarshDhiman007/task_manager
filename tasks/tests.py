from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model
from rest_framework import status
from .models import Task

User = get_user_model()

class TaskAPITestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='user1', password='pass123')
        self.other = User.objects.create_user(username='user2', password='pass123')
        self.task = Task.objects.create(title='t1', description='d', owner=self.user)

        # Get JWT tokens for both users
        resp = self.client.post('/api/token/', {'username': 'user1', 'password': 'pass123'}, format='json')
        self.user_token = resp.data['access']

        resp2 = self.client.post('/api/token/', {'username': 'user2', 'password': 'pass123'}, format='json')
        self.other_token = resp2.data['access']

    def auth(self, token):
        """Helper to authenticate with JWT token."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')

    def test_list_requires_auth(self):
        # unauthenticated -> empty list
        resp = self.client.get('/api/tasks/')
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.data['results'], [])

    def test_create_task(self):
        self.auth(self.user_token)
        resp = self.client.post('/api/tasks/', {'title': 'new'}, format='json')
        self.assertEqual(resp.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Task.objects.filter(owner=self.user).count(), 2)

    def test_only_owner_can_update(self):
        self.auth(self.other_token)
        url = f"/api/tasks/{self.task.id}/"
        resp = self.client.put(url, {
            'title': 'x',
            'description': '',
            'completed': False
        }, format='json')
        self.assertEqual(resp.status_code, status.HTTP_404_NOT_FOUND)
