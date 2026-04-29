import unittest
from contacts_manager import validate_phone, validate_email

class TestContacts(unittest.TestCase):

    def test_phone(self):
        valid, num = validate_phone("+91-9876543210")
        self.assertTrue(valid)

    def test_email(self):
        self.assertTrue(validate_email("test@gmail.com"))
        self.assertFalse(validate_email("wrongemail"))

if __name__ == "__main__":
    unittest.main()