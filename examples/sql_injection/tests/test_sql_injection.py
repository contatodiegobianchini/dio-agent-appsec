import unittest

from app import authenticate as authenticate_vulnerable
from app import create_demo_connection as create_vulnerable_db
from app_fixed import authenticate as authenticate_fixed
from app_fixed import create_demo_connection as create_fixed_db


class SqlInjectionDemonstrationTests(unittest.TestCase):
    def setUp(self):
        self.vulnerable_db = create_vulnerable_db()
        self.fixed_db = create_fixed_db()
        self.addCleanup(self.vulnerable_db.close)
        self.addCleanup(self.fixed_db.close)

    def test_legitimate_login_works_in_both_examples(self):
        self.assertTrue(
            authenticate_vulnerable(
                self.vulnerable_db, "admin", "senha-apenas-de-laboratorio"
            )
        )
        self.assertTrue(
            authenticate_fixed(
                self.fixed_db, "admin", "senha-apenas-de-laboratorio"
            )
        )

    def test_vulnerable_query_can_be_manipulated_to_bypass_password(self):
        self.assertTrue(
            authenticate_vulnerable(
                self.vulnerable_db, "admin' --", "senha-incorreta"
            )
        )

    def test_parameterized_query_rejects_the_same_manipulated_input(self):
        self.assertFalse(
            authenticate_fixed(
                self.fixed_db, "admin' --", "senha-incorreta"
            )
        )

    def test_wrong_password_is_rejected(self):
        self.assertFalse(
            authenticate_vulnerable(self.vulnerable_db, "admin", "senha-incorreta")
        )
        self.assertFalse(
            authenticate_fixed(self.fixed_db, "admin", "senha-incorreta")
        )


if __name__ == "__main__":
    unittest.main()
