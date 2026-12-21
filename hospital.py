"""Hospital information management module."""


# pylint: disable=too-few-public-methods
class Hospital:
    """Represent hospital information."""

    def __init__(self, name, location):
        """Initialize hospital name and location."""
        self.name = name
        self.location = location

    def display_info(self):
        """Display hospital information."""
        print("\n--- Hospital Information ---")
        print("Hospital Name:", self.name)
        print("Location:", self.location)


if __name__ == "__main__":
    hospital1 = Hospital("Medilife Hospital", "Chennai")
    hospital1.display_info()
