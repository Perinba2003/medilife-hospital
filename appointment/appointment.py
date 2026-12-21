"""Appointment management module for Medilife Hospital."""


# pylint: disable=too-few-public-methods
class Appointment:
    """Represent a hospital appointment."""

    def __init__(self, appointment_id, patient_name, doctor_name, date):
        """Initialize appointment information."""
        self.appointment_id = appointment_id
        self.patient_name = patient_name
        self.doctor_name = doctor_name
        self.date = date

    def display_appointment(self):
        """Display appointment details."""
        print("\n--- Appointment Details ---")
        print("Appointment ID:", self.appointment_id)
        print("Patient Name:", self.patient_name)
        print("Doctor Name:", self.doctor_name)
        print("Appointment Date:", self.date)


if __name__ == "__main__":
    appointment1 = Appointment(501, "Arun", "Dr. Kumar", "20-12-2026")
    appointment1.display_appointment()
