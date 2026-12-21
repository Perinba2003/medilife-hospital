class Appointment:
    def __init__(self, appointment_id, patient_name, doctor_name, date):
        self.appointment_id = appointment_id
        self.patient_name = patient_name
        self.doctor_name = doctor_name
        self.date = date

    def display_appointment(self):
        print("\n--- Appointment Details ---")
        print("Appointment ID:", self.appointment_id)
        print("Patient Name:", self.patient_name)
        print("Doctor Name:", self.doctor_name)
        print("Appointment Date:", self.date)


if __name__ == "__main__":
    appointment = Appointment(
        501,
        "Arun",
        "Dr. Kumar",
        "20-12-2026"
    )
    appointment.display_appointment()
