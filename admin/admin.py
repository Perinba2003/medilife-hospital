"""Admin management module for Medilife Hospital."""


# pylint: disable=too-few-public-methods
class Admin:
    """Represent a hospital administrator."""

    def __init__(self, admin_id, username, role):
        """Initialize administrator information."""
        self.admin_id = admin_id
        self.username = username
        self.role = role

    def display_admin(self):
        """Display administrator details."""
        print("\n--- Admin Details ---")
        print("Admin ID:", self.admin_id)
        print("Username:", self.username)
        print("Role:", self.role)


if __name__ == "__main__":
    admin1 = Admin(1, "hospital_admin", "System Administrator")
    admin1.display_admin()
