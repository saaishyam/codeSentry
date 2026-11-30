import unittest
from pathlib import Path
from codesentry.scanner.configuration import scan_configuration
class TestConfigurationScanner(unittest.TestCase):

    def test_detect_ssl_disabled(self):
        test_file = Path("test_config.txt")
        test_file.write_text("verify=False")

        try:
            results = scan_configuration([test_file])
            self.assertEqual(len(results), 1)
            self.assertEqual(results[0]["rule"], "verify=False")
        finally:
            test_file.unlink()