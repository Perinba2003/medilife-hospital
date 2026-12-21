import unittest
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


if __name__ == "__main__":
    unittest.main()
