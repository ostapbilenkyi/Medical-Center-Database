from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from .models import Patient

# Create your tests here.


class PatientAPITest(TestCase):
	def setUp(self):
		self.client = APIClient()
		self.url = '/api/patients/'

	def test_create_patient(self):
		data = {
			'first_name': 'John',
			'last_name': 'Doe',
			'birth_date': '1990-01-01',
			'gender': 'Male',
			'phone': '+123456789',
		}
		response = self.client.post(self.url, data, format='json')
		self.assertEqual(response.status_code, status.HTTP_201_CREATED)
		self.assertEqual(Patient.objects.count(), 1)

	def test_get_patients(self):
		Patient.objects.create(first_name='Jane', last_name='Smith')
		response = self.client.get(self.url)
		self.assertEqual(response.status_code, status.HTTP_200_OK)
		self.assertGreaterEqual(len(response.data), 1)
