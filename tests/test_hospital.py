import unittest
from unittest.mock import patch
from hospital import Hospital


class TestHospital(unittest.TestCase):

    def setUp(self):
        self.hospital = Hospital("Medilife Hospital", "Chennai")

    def test_hospital_name(self):
        self.assertEqual(self.hospital.name, "Medilife Hospital")

    def test_hospital_location(self):
        self.assertEqual(self.hospital.location, "Chennai")

    @patch("builtins.print")
    def test_display_info(self, mock_print):
        self.hospital.display_info()

        mock_print.assert_any_call("Hospital Name:", "Medilife Hospital")
        mock_print.assert_any_call("Location:", "Chennai")


if __name__ == "__main__":
    unittest.main()
