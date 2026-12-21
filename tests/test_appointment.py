import unittest
from appointment.appointment import Appointment


class TestAppointment(unittest.TestCase):

    def setUp(self):
        self.appointment = Appointment(
            501,
            "Arun",
            "Dr. Kumar",
            "20-12-2026"
        )

    def test_appointment_id(self):
        self.assertEqual(self.appointment.appointment_id, 501)

    def test_patient_name(self):
        self.assertEqual(self.appointment.patient_name, "Arun")

    def test_doctor_name(self):
        self.assertEqual(self.appointment.doctor_name, "Dr. Kumar")

    def test_appointment_date(self):
        self.assertEqual(self.appointment.date, "20-12-2026")


if __name__ == "__main__":
    unittest.main()
