class Hospital:
    def __init__(self, name, location):
        self.name = name
        self.location = location

    def display_info(self):
        print("Hospital Name:", self.name)
        print("Location:", self.location)


if __name__ == "__main__":
    hospital = Hospital("Medilife Hospital", "Chennai")
    hospital.display_info()
