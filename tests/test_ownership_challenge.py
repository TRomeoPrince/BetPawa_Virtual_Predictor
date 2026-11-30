"""Read-only site-control verification route must not expose credentials."""
import unittest
from pathlib import Path
from fastapi.testclient import TestClient
from backend.main import app

ROOT=Path(__file__).resolve().parents[1]

class OwnershipProofTests(unittest.TestCase):
    def test_independent_challenge_is_served_publicly(self):
        file=ROOT/"frontend"/".well-known"/"bpv-ownership.txt"
        expected=file.read_text(encoding="utf-8")
        response=TestClient(app).get("/.well-known/bpv-ownership.txt")
        self.assertEqual(response.status_code,200)
        self.assertEqual(response.text,expected)
        self.assertIn("Challenge: pIv_ylNqYn0MaTjRkv1wwdQCodtjeCTB",response.text)
        self.assertIn("NOT authorization for destructive testing",response.text)
        self.assertEqual(response.headers.get("x-content-type-options"),"nosniff")
        self.assertTrue(response.headers.get("content-type","").startswith("text/plain"))

if __name__=="__main__":
    unittest.main()
