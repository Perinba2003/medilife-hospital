"""Patient management module for Medilife Hospital."""


# pylint: disable=too-few-public-methods
class Patient:
    """Represent a hospital patient and their details."""

    def __init__(self, patient_id, name, age, disease):
        """Initialize patient information."""
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.disease = disease

    def display_details(self):
        """Display the patient's details."""
        print("\n--- Patient Details ---")
        print("Patient ID:", self.patient_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Disease:", self.disease)


if __name__ == "__main__":
    patient1 = Patient(101, "Arun", 25, "Fever")
    patient1.display_details()
