
from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User

from .models import StudentProfile


class StudentRegistrationTests(TestCase):

    def registration_data(self, username, student_id):
        return {
            'username': username,
            'email': username + '@example.com',
            'full_name': 'Test Student',
            'student_id': student_id,
            'department': 'CSE',
            'phone': '01800000000',
            'password1': 'StrongPass!2026',
            'password2': 'StrongPass!2026',
        }

    def test_student_registration(self):

        response = self.client.post(
            reverse('register'),
            self.registration_data('teststudent', 'TEST001')
        )

        self.assertRedirects(response, reverse('login'))

        user = User.objects.get(username='teststudent')

        self.assertTrue(
            StudentProfile.objects.filter(
                user=user,
                student_id='TEST001'
            ).exists()
        )

    def test_duplicate_student_id(self):

        self.client.post(
            reverse('register'),
            self.registration_data('studentone', 'TEST002')
        )

        response = self.client.post(
            reverse('register'),
            self.registration_data('studenttwo', 'TEST002')
        )

        self.assertEqual(response.status_code, 200)

        self.assertContains(
            response,
            'This student ID is already registered.'
        )

        self.assertFalse(
            User.objects.filter(username='studenttwo').exists()
        )
