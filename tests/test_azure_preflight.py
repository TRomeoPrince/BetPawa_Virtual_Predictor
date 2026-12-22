from __future__ import annotations
import unittest
from pathlib import Path
from unittest.mock import patch
from backend.azure_preflight import validate_azure_environment

class AzurePreflightTests(unittest.TestCase):
    def valid_env(self):
        return {
            "BPV_AZURE_VM": "true",
            "PREDICTOR_DB_PATH": "/var/lib/bpv/data/predictor.db",
            "PREDICTOR_ADMIN_PASSWORD": "a-long-private-test-password",
        }

    def test_local_environment_skips_azure_checks(self):
        validate_azure_environment({})

    def test_valid_vm_environment_passes(self):
        with patch.object(Path, "mkdir"), patch("os.access", return_value=True):
            validate_azure_environment(self.valid_env())

    def test_rejects_database_outside_managed_disk(self):
        env = self.valid_env()
        env["PREDICTOR_DB_PATH"] = "/tmp/predictor.db"
        with self.assertRaisesRegex(RuntimeError, "attached managed disk"):
            validate_azure_environment(env)

    def test_rejects_short_admin_password(self):
        env = self.valid_env()
        env["PREDICTOR_ADMIN_PASSWORD"] = "short"
        with self.assertRaisesRegex(RuntimeError, "12 characters"):
            validate_azure_environment(env)

    def test_rejects_placeholder_admin_password(self):
        env = self.valid_env()
        env["PREDICTOR_ADMIN_PASSWORD"] = "CHANGE_ME_NOW"
        with self.assertRaisesRegex(RuntimeError, "private password"):
            validate_azure_environment(env)

if __name__ == "__main__":
    unittest.main()
