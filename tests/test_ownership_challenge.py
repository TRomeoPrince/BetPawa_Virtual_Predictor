"""A completed one-time ownership proof must no longer be publicly exposed."""
import unittest
from pathlib import Path
from fastapi.testclient import TestClient
from backend.main import app

ROOT = Path(__file__).resolve().parents[1]

class OwnershipProofRetirementTests(unittest.TestCase):
    def test_temporary_ownership_challenge_has_been_retired(self):
        self.assertFalse((ROOT / "frontend" / ".well-known" / "bpv-ownership.txt").exists())
        with TestClient(app) as client:
            response = client.get("/.well-known/bpv-ownership.txt")
        self.assertEqual(response.status_code, 404)

if __name__ == "__main__":
    unittest.main()
