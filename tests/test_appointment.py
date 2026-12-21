import unittest
from unittest.mock import patch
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

    @patch("builtins.print")
    def test_display_appointment(self, mock_print):
        self.appointment.display_appointment()

        mock_print.assert_any_call("Appointment ID:", 501)
        mock_print.assert_any_call("Patient Name:", "Arun")
        mock_print.assert_any_call("Doctor Name:", "Dr. Kumar")
        mock_print.assert_any_call("Appointment Date:", "20-12-2026")


if __name__ == "__main__":
    unittest.main()

