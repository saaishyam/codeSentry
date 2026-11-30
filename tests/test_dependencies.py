import unittest
import tempfile
from pathlib import Path
from codesentry.scanner.dependencies import find_dependency_files


class TestDependencyScanner(unittest.TestCase):

    def test_parse_requirements(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            test_file = Path(temp_dir) / "requirements.txt"

            test_file.write_text(
                "requests==2.31.0\n"
                "# comment\n"
                "flask==3.0.0\n"
            )

            results = find_dependency_files([test_file])

            self.assertEqual(results, [
                ["requests", "2.31.0"],
                ["flask", "3.0.0"]
            ])


if __name__ == "__main__":
    unittest.main()