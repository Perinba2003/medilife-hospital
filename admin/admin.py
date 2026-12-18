class Admin:
    def __init__(self, admin_id, username, role):
        self.admin_id = admin_id
        self.username = username
        self.role = role

    def display_admin(self):
        print("\n--- Admin Details ---")
        print("Admin ID:", self.admin_id)
        print("Username:", self.username)
        print("Role:", self.role)


admin = Admin(1, "hospital_admin", "System Administrator")
admin.display_admin()
