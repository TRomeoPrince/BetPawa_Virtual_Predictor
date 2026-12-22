from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from backend.azure_preflight import validate_azure_environment


class AzurePreflightTests(unittest.TestCase):
    def azure_env(self, root: Path) -> dict[str, str]:
        return {
            "WEBSITE_SITE_NAME": "bpv-test",
            "WEBSITES_ENABLE_APP_SERVICE_STORAGE": "true",
            "PREDICTOR_DB_PATH": str(root / "data" / "predictor.db"),
            "PREDICTOR_ADMIN_PASSWORD": "a-long-private-test-password",
            "PREDICTOR_PUBLIC_BASE_URL": "https://bpv-test.azurewebsites.net",
        }

    def test_local_environment_skips_azure_checks(self):
        validate_azure_environment({})

    def test_valid_azure_environment_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = self.azure_env(Path(tmp))
            env["PREDICTOR_DB_PATH"] = "/home/data/predictor.db"
            validate_azure_environment(env)

    def test_rejects_ephemeral_database_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = self.azure_env(Path(tmp))
            env["PREDICTOR_DB_PATH"] = "/tmp/predictor.db"
            with self.assertRaisesRegex(RuntimeError, "persistent /home"):
                validate_azure_environment(env)

    def test_rejects_disabled_persistent_storage(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = self.azure_env(Path(tmp))
            env["WEBSITES_ENABLE_APP_SERVICE_STORAGE"] = "false"
            with self.assertRaisesRegex(RuntimeError, "persistent storage"):
                validate_azure_environment(env)

    def test_rejects_short_admin_password(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = self.azure_env(Path(tmp))
            env["PREDICTOR_ADMIN_PASSWORD"] = "short"
            with self.assertRaisesRegex(RuntimeError, "12 characters"):
                validate_azure_environment(env)

    def test_rejects_non_https_public_url(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = self.azure_env(Path(tmp))
            env["PREDICTOR_PUBLIC_BASE_URL"] = "http://bpv-test.azurewebsites.net"
            with self.assertRaisesRegex(RuntimeError, "HTTPS"):
                validate_azure_environment(env)


if __name__ == "__main__":
    unittest.main()
