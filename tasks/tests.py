from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Task


class TaskAPITestSuite(APITestCase):
    def setUp(self):
        self.register_url = reverse('auth_register')
        self.login_url = reverse('token_obtain_pair')
        self.tasks_url = reverse('task-list')

        self.user1 = User.objects.create_user(
            username='alice', password='StrongPassword123!'
        )
        self.user2 = User.objects.create_user(
            username='bob', password='StrongPassword123!'
        )

        self.alice_task = Task.objects.create(
            owner=self.user1,
            title='Deploy API',
            description='Configure Gunicorn and Docker',
            priority=Task.Priority.HIGH,
            completed=False,
        )
        self.bob_task = Task.objects.create(
            owner=self.user2,
            title='Write Docs',
            priority=Task.Priority.LOW,
            completed=True,
        )

    def authenticate(self, username, password='StrongPassword123!'):
        response = self.client.post(
            self.login_url,
            {'username': username, 'password': password},
            format='json',
        )
        token = response.data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')

    def test_user_registration_and_jwt_login(self):
        reg_res = self.client.post(
            self.register_url,
            {'username': 'charlie', 'email': 'c@example.com', 'password': 'StrongPassword123!'},
            format='json',
        )
        self.assertEqual(reg_res.status_code, status.HTTP_201_CREATED)

        login_res = self.client.post(
            self.login_url,
            {'username': 'charlie', 'password': 'StrongPassword123!'},
            format='json',
        )
        self.assertEqual(login_res.status_code, status.HTTP_200_OK)
        self.assertIn('access', login_res.data)
        self.assertIn('refresh', login_res.data)

    def test_unauthenticated_access_blocked(self):
        response = self.client.get(self.tasks_url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_user_only_sees_own_tasks(self):
        self.authenticate('alice')
        response = self.client.get(self.tasks_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], 1)
        self.assertEqual(response.data['results'][0]['title'], 'Deploy API')

    def test_cross_user_task_access_returns_404(self):
        self.authenticate('alice')
        bob_detail_url = reverse('task-detail', kwargs={'pk': self.bob_task.id})
        response = self.client.get(bob_detail_url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_create_task_automatically_assigns_owner(self):
        self.authenticate('alice')
        response = self.client.post(
            self.tasks_url,
            {'title': 'Add CI Pipeline', 'priority': 'MEDIUM'},
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['owner'], 'alice')
        self.assertEqual(Task.objects.filter(owner=self.user1).count(), 2)

    def test_filter_and_search_tasks(self):
        self.authenticate('alice')
        Task.objects.create(
            owner=self.user1,
            title='Buy groceries',
            priority=Task.Priority.LOW,
            completed=True,
        )

        high_priority = self.client.get(f'{self.tasks_url}?priority=HIGH')
        self.assertEqual(high_priority.data['count'], 1)

        search_res = self.client.get(f'{self.tasks_url}?search=Docker')
        self.assertEqual(search_res.data['count'], 1)
        self.assertEqual(search_res.data['results'][0]['title'], 'Deploy API')