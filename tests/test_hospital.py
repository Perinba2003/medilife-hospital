import unittest

from hospital import Hospital


class TestHospital(unittest.TestCase):

    def test_hospital_name(self):
        hospital = Hospital("Medilife Hospital", "Chennai")
        self.assertEqual(hospital.name, "Medilife Hospital")

    def test_hospital_location(self):
        hospital = Hospital("Medilife Hospital", "Chennai")
        self.assertEqual(hospital.location, "Chennai")


if __name__ == "__main__":
    unittest.main()
