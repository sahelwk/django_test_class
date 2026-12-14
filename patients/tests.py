from django.test import TestCase
from django.urls import reverse

from .models import Patient


class PatientCrudTests(TestCase):
    def setUp(self):
        self.patient = Patient.objects.create(
            name="Ali",
            age=30,
            gender="Male",
            phone="123456",
            address="Tehran",
        )

    def test_edit_page_contains_current_patient_data(self):
        response = self.client.get(
            reverse("patient_edit", args=[self.patient.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'value="Ali"')
        self.assertContains(response, 'value="30"')
        self.assertContains(response, 'value="Male" selected')

    def test_update_patient_changes_existing_record(self):
        response = self.client.post(
            reverse("update_patient", args=[self.patient.pk]),
            {
                "name": "Sara",
                "age": 25,
                "gender": "Female",
                "phone": "654321",
                "address": "Shiraz",
            },
        )

        self.assertRedirects(response, reverse("patient_list"))
        self.patient.refresh_from_db()
        self.assertEqual(self.patient.name, "Sara")
        self.assertEqual(self.patient.age, 25)
        self.assertEqual(self.patient.gender, "Female")
        self.assertEqual(self.patient.phone, "654321")
        self.assertEqual(self.patient.address, "Shiraz")

    def test_delete_patient_removes_existing_record(self):
        response = self.client.post(
            reverse("delete_patient", args=[self.patient.pk])
        )

        self.assertRedirects(response, reverse("patient_list"))
        self.assertFalse(Patient.objects.filter(pk=self.patient.pk).exists())

    def test_delete_patient_rejects_get_request(self):
        response = self.client.get(
            reverse("delete_patient", args=[self.patient.pk])
        )

        self.assertEqual(response.status_code, 405)
        self.assertTrue(Patient.objects.filter(pk=self.patient.pk).exists())
