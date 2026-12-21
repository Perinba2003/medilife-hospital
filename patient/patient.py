class Patient:
    def __init__(self, patient_id, name, age, disease):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.disease = disease

    def display_details(self):
        print("\n--- Patient Details ---")
        print("Patient ID:", self.patient_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Disease:", self.disease)


if __name__ == "__main__":
    patient1 = Patient(101, "Arun", 25, "Fever")
    patient1.display_details()
