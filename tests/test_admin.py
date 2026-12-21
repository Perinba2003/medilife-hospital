import unittest
from unittest.mock import patch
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

    @patch("builtins.print")
    def test_display_admin(self, mock_print):
        self.admin.display_admin()

        mock_print.assert_any_call("Admin ID:", 1)
        mock_print.assert_any_call("Username:", "hospital_admin")
        mock_print.assert_any_call("Role:", "System Administrator")


if __name__ == "__main__":
    unittest.main()
