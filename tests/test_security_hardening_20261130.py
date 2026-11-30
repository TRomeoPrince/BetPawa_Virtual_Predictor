"""Regression checks for non-disruptive BPV security controls."""
import os
import unittest
from unittest.mock import patch
from fastapi.testclient import TestClient
from backend import main, purchase_requests

class SecurityHardeningTests(unittest.TestCase):
    def setUp(self):
        self.client=TestClient(main.app)
    def tearDown(self):
        self.client.close()

    def test_security_headers_on_public_and_unauthenticated_routes(self):
        for path in ("/", "/login", "/api/auth/me", "/.well-known/bpv-ownership.txt"):
            with self.subTest(path=path):
                response=self.client.get(path,follow_redirects=False)
                self.assertEqual(response.headers.get("X-Frame-Options"),"DENY")
                self.assertEqual(response.headers.get("X-Content-Type-Options"),"nosniff")
                self.assertEqual(response.headers.get("Referrer-Policy"),
                                 "strict-origin-when-cross-origin")
                self.assertIn("frame-ancestors 'none'",
                              response.headers.get("Content-Security-Policy",""))
                self.assertIn("script-src",
                              response.headers.get("Content-Security-Policy-Report-Only",""))
                self.assertIn("camera=()",response.headers.get("Permissions-Policy",""))

    def test_cross_site_requests_denied_even_when_route_has_no_origin_helper(self):
        payload={"username":"not-a-real-user","password":"not-a-real-password"}
        with patch.dict(os.environ,{"PREDICTOR_PUBLIC_BASE_URL":"https://bpvirtual.cc.cd"}):
            for headers in (
                {"Origin":"https://not-bpv.example"},
                {"Origin":"null"},
                {"Referer":"https://attacker.example/page"},
                {"Sec-Fetch-Site":"cross-site"},
                {"Origin":"https://bpvirtual.cc.cd.attacker.example"},
                {"Origin":"http://bpvirtual.cc.cd"},
            ):
                with self.subTest(headers=headers):
                    result=self.client.post("/api/auth/login",json=payload,headers=headers)
                    self.assertEqual(result.status_code,403)
                    self.assertEqual(result.headers["X-Frame-Options"],"DENY")
            allowed=self.client.post("/api/auth/login",json=payload,
                  headers={"Origin":"https://bpvirtual.cc.cd","Sec-Fetch-Site":"same-origin"})
            self.assertEqual(allowed.status_code,401)

    def test_hsts_only_on_https_or_public_https_configuration(self):
        with patch.dict(os.environ,{"PREDICTOR_PUBLIC_BASE_URL":"https://bpvirtual.cc.cd"}):
            result=self.client.get("/")
            self.assertEqual(result.headers["Strict-Transport-Security"],"max-age=86400")
            self.assertNotIn("includeSubDomains",result.headers["Strict-Transport-Security"])
        with patch.dict(os.environ,{"PREDICTOR_PUBLIC_BASE_URL":""}):
            result=self.client.get("/")
            self.assertNotIn("strict-transport-security",result.headers)

    def test_pdf_receipts_require_trailer_and_reject_active_actions(self):
        valid=b"%PDF-1.7\n1 0 obj\n<< /Type /Catalog >>\nendobj\n%%EOF"
        self.assertEqual(purchase_requests._mime(valid),"application/pdf")
        for data in (
            b"%PDF-1.7\nno-eof",
            b"%PDF-1.7\n/JavaScript (alert)\n%%EOF",
            b"%PDF-1.7\n/J#53 (alert)\n%%EOF",
            b"%PDF-1.7\n/Launch (command)\n%%EOF",
            b"%PDF-1.7\n/EmbeddedFiles\n%%EOF",
            b"%PDF-1.7\n/OpenAction\n%%EOF",
        ):
            with self.subTest(data=data):
                with self.assertRaises(ValueError):
                    purchase_requests._mime(data)

if __name__=="__main__":
    unittest.main()
