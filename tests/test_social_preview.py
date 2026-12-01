"""Social-sharing metadata must resolve to a public, valid JPEG image."""
from io import BytesIO
import unittest
from fastapi.testclient import TestClient
from PIL import Image
from backend import main


class SocialPreviewTests(unittest.TestCase):
    def test_public_landing_exposes_absolute_social_metadata(self):
        with TestClient(main.app) as client:
            response = client.get("/")
        self.assertEqual(response.status_code, 200)
        html = response.text
        self.assertIn('property="og:title"', html)
        self.assertIn('property="og:description"', html)
        self.assertIn('property="og:image"', html)
        self.assertIn('name="twitter:card" content="summary_large_image"', html)
        self.assertIn('content="https://bpvirtual.cc.cd/social-preview.jpg?v=20261201b"', html)
        self.assertIn('property="og:image:width" content="1200"', html)
        self.assertIn('property="og:image:height" content="630"', html)

    def test_public_home_head_is_accepted_by_preview_crawlers(self):
        with TestClient(main.app) as client:
            head = client.head("/", headers={"User-Agent": "WhatsApp/2.25"})
            get = client.get("/", headers={"User-Agent": "WhatsApp/2.25"})
        self.assertEqual(head.status_code, 200)
        self.assertEqual(get.status_code, 200)
        self.assertIn("text/html", head.headers.get("content-type", ""))
        self.assertEqual(head.content, b"")
        self.assertIn('property="og:image"', get.text)

    def test_preview_is_public_jpeg_and_correct_size(self):
        with TestClient(main.app) as client:
            response = client.get("/social-preview.jpg")
            head = client.head("/social-preview.jpg")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(head.status_code, 200)
        self.assertTrue(response.headers.get("content-type", "").startswith("image/jpeg"))
        self.assertEqual(response.headers.get("x-content-type-options"), "nosniff")
        self.assertIn("public", response.headers.get("cache-control", ""))
        self.assertTrue(response.content.startswith(bytes((255, 216))))
        self.assertLess(len(response.content), 600_000)
        image = Image.open(BytesIO(response.content))
        self.assertEqual(image.format, "JPEG")
        self.assertEqual(image.size, (1200, 630))
        self.assertEqual(head.headers["content-type"], "image/jpeg")

if __name__ == "__main__":
    unittest.main()
