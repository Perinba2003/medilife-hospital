class Hospital:
    def __init__(self, name, location):
        self.name = name
        self.location = location

    def display_info(self):
        print("Hospital Name:", self.name)
        print("Location:", self.location)


hospital = Hospital("Medilife Hospital", "Chennai")
hospital.display_info()
