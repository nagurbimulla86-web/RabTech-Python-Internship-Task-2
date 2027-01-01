
import json
import os
import tempfile
import unittest

from diagnostics_tool.diagnostics import run_diagnostics


class TestDiagnostics(unittest.TestCase):

    def test_basic_diagnostics(self):
        result = run_diagnostics()

        self.assertIn("python_version", result)
        self.assertIn("operating_system", result)
        self.assertIn("disk_space", result)
        self.assertIn("developer_tools", result)
        self.assertEqual(result["errors"], [])

    def test_missing_dependency(self):
        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".json",
            delete=False
        ) as file:
            json.dump(
                {"required_modules": ["unknown_module_xyz"]},
                file
            )
            config_path = file.name

        try:
            result = run_diagnostics(config_path)
            self.assertEqual(
                result["dependencies"]["unknown_module_xyz"],
                "MISSING"
            )
        finally:
            os.remove(config_path)

    def test_invalid_json(self):
        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".json",
            delete=False
        ) as file:
            file.write("{invalid json")
            config_path = file.name

        try:
            result = run_diagnostics(config_path)
            self.assertTrue(result["errors"])
        finally:
            os.remove(config_path)

    def test_missing_config(self):
        result = run_diagnostics(
            "file_that_does_not_exist_123.json"
        )
        self.assertTrue(result["errors"])


if __name__ == "__main__":
    unittest.main()
