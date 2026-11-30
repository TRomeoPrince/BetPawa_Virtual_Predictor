"""Win Proof screenshot submission, authorization, moderation and publication."""
import base64
import io
import os
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

from fastapi.testclient import TestClient
from PIL import Image

from backend import access, db, win_proofs


def screenshot():
    stream = io.BytesIO()
    Image.new("RGB", (240, 160), "green").save(stream, "PNG")
    return "data:image/png;base64," + base64.b64encode(stream.getvalue()).decode()


class WinProofTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.before = (access.DB, db.DB)
        access.DB = db.DB = Path(self.tmp.name) / "db.sqlite"
        self.env = patch.dict(os.environ, {"PREDICTOR_ADMIN_PASSWORD":"WinProofTestPassword2026!"})
        self.env.start()
        from backend import main
        self.app = main
        access.ensure_bootstrap_admin()
        self.guest=TestClient(main.app)
        self.member=TestClient(main.app)
        self.admin=TestClient(main.app)
        self.member.post("/api/auth/signup",json={
            "username":"proofuser", "display_name":"Proof member", "email":"proof@example.com",
            "password":"VerySecureProofPassword2026!","age_confirmed":True
        })
        login=self.admin.post("/api/auth/login",json={"username":"admin","password":"WinProofTestPassword2026!"})
        self.assertEqual(login.status_code,200,login.text)
        changed=self.admin.post("/api/auth/change-password",json={
            "current_password":"WinProofTestPassword2026!",
            "new_password":"WinProofTestChangedAdminPassword2026!"
        })
        self.assertEqual(changed.status_code,200,changed.text)
        login=self.admin.post("/api/auth/login",json={
            "username":"admin","password":"WinProofTestChangedAdminPassword2026!"
        })
        self.assertEqual(login.status_code,200,login.text)

    def tearDown(self):
        self.guest.close();self.member.close();self.admin.close()
        access.DB,db.DB=self.before
        self.env.stop();self.tmp.cleanup()

    def test_submission_is_private_until_admin_approval(self):
        img=screenshot()
        self.assertEqual(self.guest.post("/api/win-proofs",json={"image_base64":img,"consent":True}).status_code,401)
        self.assertEqual(self.member.post("/api/win-proofs",json={"image_base64":img,"consent":False}).status_code,400)
        r=self.member.post("/api/win-proofs",json={"image_base64":img,"consent":True})
        self.assertEqual(r.status_code,200,r.text)
        proof_id=r.json()["id"]
        self.assertEqual(self.guest.get("/api/win-proofs").json()["items"],[])
        self.assertEqual(self.guest.get(f"/api/win-proofs/{proof_id}/image").status_code,404)
        self.assertEqual(self.member.get(f"/api/win-proofs/{proof_id}/image").status_code,200)
        self.assertEqual(self.member.get("/api/admin/win-proofs").status_code,403)
        self.assertEqual(self.member.post(f"/api/admin/win-proofs/{proof_id}/review",json={"decision":"approved"}).status_code,403)
        self.assertEqual(self.admin.get("/api/admin/win-proofs").json()["items"][0]["username"],"proofuser")
        self.assertEqual(self.admin.post(f"/api/admin/win-proofs/{proof_id}/review",json={"decision":"approved"}).status_code,200)
        published=self.guest.get("/api/win-proofs").json()["items"]
        self.assertEqual(len(published),1)
        self.assertEqual(published[0]["caption"],"Submitted by @proofuser")
        self.assertEqual(self.guest.get(f"/api/win-proofs/{proof_id}/image").status_code,200)
        self.assertEqual(self.admin.post(f"/api/admin/win-proofs/{proof_id}/review",json={"decision":"rejected"}).status_code,200)
        self.assertEqual(self.guest.get("/api/win-proofs").json()["items"],[])
        self.assertEqual(self.guest.get(f"/api/win-proofs/{proof_id}/image").status_code,404)

    def test_featured_community_is_approved_recent_distinct_and_excludes_owner(self):
        from backend import win_proofs
        img=screenshot()
        owner=self.admin.post("/api/win-proofs",json={"image_base64":img,"consent":True})
        self.assertEqual(owner.status_code,200,owner.text)
        self.assertEqual(self.admin.post(
            "/api/admin/win-proofs/{}/review".format(owner.json()["id"]),
            json={"decision":"approved"}).status_code,200)
        self.assertEqual(self.guest.get("/api/win-proofs").json()["featured_community"],[])

        first=self.member.post("/api/win-proofs",json={"image_base64":img,"consent":True})
        self.assertEqual(first.status_code,200,first.text)
        self.assertEqual(self.admin.post(
            "/api/admin/win-proofs/{}/review".format(first.json()["id"]),
            json={"decision":"approved"}).status_code,200)
        featured=self.guest.get("/api/win-proofs").json()["featured_community"]
        self.assertEqual(len(featured),1)
        self.assertEqual(featured[0]["username"],"proofuser")
        self.assertEqual(featured[0]["id"],first.json()["id"])
        self.assertNotIn(owner.json()["id"],[x["id"] for x in featured])

        # Later approvals replace older screenshots for the same contributor.
        second=self.member.post("/api/win-proofs",json={"image_base64":img,"consent":True})
        self.assertEqual(second.status_code,200,second.text)
        self.assertEqual(self.admin.post(
            "/api/admin/win-proofs/{}/review".format(second.json()["id"]),
            json={"decision":"approved"}).status_code,200)
        featured=self.guest.get("/api/win-proofs").json()["featured_community"]
        self.assertEqual(featured[0]["id"],second.json()["id"])
        self.assertLessEqual(len(featured),4)

        # A later moderation rejection removes the screenshot from the live list.
        self.assertEqual(self.admin.post(
            "/api/admin/win-proofs/{}/review".format(second.json()["id"]),
            json={"decision":"rejected"}).status_code,200)
        featured=self.guest.get("/api/win-proofs").json()["featured_community"]
        self.assertEqual([x["id"] for x in featured],[first.json()["id"]])
        self.assertEqual(win_proofs.featured_community(1)[0]["id"],first.json()["id"])

    def test_admin_review_queue_is_paginated_and_archives_are_retained(self):
        # Moderation is a queue; older approved screenshots must remain
        # accessible without flooding the admin interface.
        con=win_proofs.connect()
        try:
            member_id=con.execute(
                "SELECT id FROM accounts WHERE username='proofuser'").fetchone()[0]
            for i in range(27):
                status="pending" if i<19 else "approved" if i<25 else "rejected"
                con.execute(
                    "INSERT INTO win_proofs(account_id,image_name,status,created_at) "
                    "VALUES(?,?,?,?)",
                    (member_id,"fixture_"+str(i)+".webp",status,
                     "2026-11-30T10:00:00+00:00"))
            con.commit()
        finally:
            con.close()
        self.assertIn(self.guest.get("/api/admin/win-proofs").status_code,(401,403))
        first=self.admin.get("/api/admin/win-proofs")
        self.assertEqual(first.status_code,200,first.text)
        body=first.json()
        self.assertEqual(body["status"],"pending")
        self.assertEqual(body["total"],19)
        self.assertEqual(body["counts"],
                         {"all":27,"pending":19,"approved":6,"rejected":2})
        self.assertEqual(body["page"],1)
        self.assertEqual(body["pages"],2)
        self.assertEqual(len(body["items"]),12)
        second=self.admin.get("/api/admin/win-proofs?status=pending&page=2")
        self.assertEqual(second.status_code,200)
        self.assertEqual(len(second.json()["items"]),7)
        self.assertTrue(set(x["id"] for x in second.json()["items"]).isdisjoint(
            set(x["id"] for x in body["items"])))
        # Outdated pages after moderating a large batch snap to the last page.
        clamped=self.admin.get("/api/admin/win-proofs?status=approved&page=99")
        self.assertEqual(clamped.status_code,200)
        self.assertEqual(clamped.json()["page"],1)
        self.assertEqual(len(clamped.json()["items"]),6)
        all_rows=self.admin.get("/api/admin/win-proofs?status=all&page=3&per_page=12")
        self.assertEqual(all_rows.status_code,200)
        self.assertEqual(all_rows.json()["total"],27)
        self.assertEqual(len(all_rows.json()["items"]),3)
        for query in ("status=unknown","page=0","per_page=25"):
            self.assertEqual(self.admin.get("/api/admin/win-proofs?"+query).status_code,400)

    def test_admin_bulk_import_labels_as_community_without_exposing_admin_as_winner(self):
        image_bytes = base64.b64decode(screenshot().split(",", 1)[1])
        stream = io.BytesIO()
        with zipfile.ZipFile(stream, "w", zipfile.ZIP_DEFLATED) as archive:
            archive.writestr("private-ready-1.png", image_bytes)
            archive.writestr("private-ready-2.png", image_bytes)
            archive.writestr("manifest.json", '{"note":"Not a screenshot; ignore this"}')
        zip_data = base64.b64encode(stream.getvalue()).decode("ascii")
        payload = {"archive_base64": zip_data, "redaction_confirmed": True}
        self.assertIn(
            self.guest.post("/api/admin/win-proofs/import", json=payload).status_code,
            (401, 403),
        )
        self.assertIn(
            self.member.post("/api/admin/win-proofs/import", json=payload).status_code,
            (401, 403),
        )
        self.assertEqual(
            self.admin.post("/api/admin/win-proofs/import",
                            json={**payload, "redaction_confirmed": False}).status_code,
            400,
        )
        accepted = self.admin.post("/api/admin/win-proofs/import", json=payload)
        self.assertEqual(accepted.status_code, 200, accepted.text)
        self.assertEqual(accepted.json()["imported"], 2)
        public = self.guest.get("/api/win-proofs").json()["items"]
        self.assertEqual(len(public), 2)
        self.assertEqual(self.guest.get("/api/win-proofs").json()["approved_count"],2)
        self.assertTrue(all(x["source_type"] == "owner" for x in public))
        self.assertTrue(all(x["caption"] == "Owner-submitted betting result" for x in public))
        self.assertTrue(all(x["caption"] != "Won by @admin" for x in public))
        self.assertTrue(all(self.guest.get(x["image_url"]).status_code == 200 for x in public))

    def test_curated_zip_can_attribute_only_confirmed_whatsapp_contributors(self):
        raw = base64.b64decode(screenshot().split(",", 1)[1])
        stream = io.BytesIO()
        with zipfile.ZipFile(stream,"w",zipfile.ZIP_DEFLATED) as bundle:
            for name in ("a.webp","b.webp","c.webp","d.webp"):
                bundle.writestr(name,raw)
        base={"archive_base64":base64.b64encode(stream.getvalue()).decode("ascii"),
              "redaction_confirmed":True}
        wrong={**base,"attributions":{"not-in-zip.webp":"king"}}
        self.assertEqual(self.admin.post("/api/admin/win-proofs/import",json=wrong).status_code,400)
        names={"a.webp":"king","b.webp":"unknown","c.webp":"notorious"}
        approved=self.admin.post("/api/admin/win-proofs/import",
                                 json={**base,"attributions":names})
        self.assertEqual(approved.status_code,200,approved.text)
        public=self.guest.get("/api/win-proofs").json()
        self.assertEqual(public["approved_count"],4)
        by_name={x["username"]:x for x in public["items"]}
        for handle in ("king","unknown","notorious"):
            self.assertEqual(by_name[handle]["source_type"],"whatsapp")
            self.assertEqual(by_name[handle]["caption"],"Submitted by @"+handle)
        self.assertTrue(any(x["source_type"]=="owner" for x in public["items"]))
        rejected=self.admin.post("/api/admin/win-proofs/import",
                                 json={**base,"attributions":{"a.webp":"somebodyelse"}})
        self.assertEqual(rejected.status_code,400)
        self.assertEqual(self.guest.get("/api/win-proofs").json()["approved_count"],4)

    def test_bad_curated_archive_does_not_publish_anything(self):
        invalid = base64.b64encode(b"not a zip").decode("ascii")
        response = self.admin.post("/api/admin/win-proofs/import", json={
            "archive_base64": invalid, "redaction_confirmed": True
        })
        self.assertEqual(response.status_code, 400)
        self.assertEqual(self.guest.get("/api/win-proofs").json()["items"], [])

    def test_wrong_image_and_right_to_remove(self):
        self.assertEqual(self.member.post("/api/win-proofs",json={"image_base64":base64.b64encode(b"hello").decode(),"consent":True}).status_code,400)
        r=self.member.post("/api/win-proofs",json={"image_base64":screenshot(),"consent":True})
        proof_id=r.json()["id"]
        self.assertEqual(self.guest.delete(f"/api/win-proofs/{proof_id}").status_code,401)
        self.assertEqual(self.member.delete(f"/api/win-proofs/{proof_id}").status_code,200)
        self.assertEqual(self.member.get("/api/win-proofs/mine").json()["items"],[])
        self.assertEqual(self.guest.get(f"/api/win-proofs/{proof_id}/image").status_code,404)


if __name__=="__main__":
    unittest.main()
