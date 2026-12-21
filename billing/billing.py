"""Billing management module for Medilife Hospital."""


# pylint: disable=too-few-public-methods
class Billing:
    """Calculate and display hospital billing details."""

    def __init__(self, patient_id, consultation_fee, medicine_fee, room_fee):
        """Initialize patient billing information."""
        self.patient_id = patient_id
        self.consultation_fee = consultation_fee
        self.medicine_fee = medicine_fee
        self.room_fee = room_fee

    def calculate_bill(self):
        """Calculate and display the total hospital bill."""
        total = self.consultation_fee + self.medicine_fee + self.room_fee

        print("\n--- Billing Details ---")
        print("Patient ID:", self.patient_id)
        print("Consultation Fee:", self.consultation_fee)
        print("Medicine Fee:", self.medicine_fee)
        print("Room Fee:", self.room_fee)
        print("Total Bill:", total)


if __name__ == "__main__":
    bill1 = Billing(101, 500, 800, 1000)
    bill1.calculate_bill()
