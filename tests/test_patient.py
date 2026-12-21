import unittest
from unittest.mock import patch
from patient.patient import Patient


class TestPatient(unittest.TestCase):

    def setUp(self):
        self.patient = Patient(101, "Arun", 25, "Fever")

    def test_patient_id(self):
        self.assertEqual(self.patient.patient_id, 101)

    def test_patient_name(self):
        self.assertEqual(self.patient.name, "Arun")

    def test_patient_age(self):
        self.assertEqual(self.patient.age, 25)

    def test_patient_disease(self):
        self.assertEqual(self.patient.disease, "Fever")

    @patch("builtins.print")
    def test_display_details(self, mock_print):
        self.patient.display_details()

        mock_print.assert_any_call("Patient ID:", 101)
        mock_print.assert_any_call("Name:", "Arun")
        mock_print.assert_any_call("Age:", 25)
        mock_print.assert_any_call("Disease:", "Fever")


if __name__ == "__main__":
    unittest.main()
