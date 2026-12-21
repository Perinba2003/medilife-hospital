import unittest
from admin.admin import Admin


class TestAdmin(unittest.TestCase):

    def setUp(self):
        self.admin = Admin(1, "hospital_admin", "System Administrator")

    def test_admin_id(self):
        self.assertEqual(self.admin.admin_id, 1)

    def test_admin_username(self):
        self.assertEqual(self.admin.username, "hospital_admin")

    def test_admin_role(self):
        self.assertEqual(self.admin.role, "System Administrator")


if __name__ == "__main__":
    unittest.main()
