import unittest
from hospital import Hospital


class TestHospital(unittest.TestCase):

    def setUp(self):
        self.hospital = Hospital("Medilife Hospital", "Chennai")

    def test_hospital_name(self):
        self.assertEqual(self.hospital.name, "Medilife Hospital")

    def test_hospital_location(self):
        self.assertEqual(self.hospital.location, "Chennai")


if __name__ == "__main__":
    unittest.main()
