class Billing:
    def __init__(self, patient_id, consultation_fee, medicine_fee, room_fee):
        self.patient_id = patient_id
        self.consultation_fee = consultation_fee
        self.medicine_fee = medicine_fee
        self.room_fee = room_fee

    def calculate_bill(self):
        total = self.consultation_fee + self.medicine_fee + self.room_fee

        print("\n--- Hospital Billing Details ---")
        print("Patient ID:", self.patient_id)
        print("Consultation Fee:", self.consultation_fee)
        print("Medicine Fee:", self.medicine_fee)
        print("Room Fee:", self.room_fee)
        print("Total Bill:", total)


if __name__ == "__main__":
    bill = Billing(101, 500, 800, 1000)
    bill.calculate_bill()
