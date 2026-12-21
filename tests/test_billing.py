import unittest
from billing.billing import Billing
from unittest.mock import patch


class TestBilling(unittest.TestCase):

    def setUp(self):
        self.bill = Billing(101, 500, 800, 1000)

    def test_patient_id(self):
        self.assertEqual(self.bill.patient_id, 101)

    def test_consultation_fee(self):
        self.assertEqual(self.bill.consultation_fee, 500)

    def test_medicine_fee(self):
        self.assertEqual(self.bill.medicine_fee, 800)

    def test_room_fee(self):
        self.assertEqual(self.bill.room_fee, 1000)

    @patch("builtins.print")
    def test_calculate_bill(self, mock_print):
        self.bill.calculate_bill()
        mock_print.assert_any_call("Total Bill:", 2300)


if __name__ == "__main__":
    unittest.main()
