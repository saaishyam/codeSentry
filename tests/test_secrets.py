import unittest
from pathlib import Path
from codesentry.scanner.secrets import scan_secrets

class TestSecretScanner(unittest.TestCase):

    def test_detect_password(self):
        test_file = Path("test_secret.txt")
        test_file.write_text('password = "demo123"')

        try:
            results = scan_secrets([test_file])
            self.assertEqual(len(results), 1)
            self.assertEqual(results[0]["type"],"password")
        finally:
            test_file.unlink()

    def test_no_secret(self):
        test_file = Path("test_clean.txt")
        test_file.write_text('Hello, this is a normal text.')
        
        try:
            results = scan_secrets([test_file])
            self.assertEqual(len(results), 0)
        finally:
                test_file.unlink()
