"""Member-submitted win screenshots: private moderation and safe public gallery.

Submissions are claims by members. Approval confirms suitability for publication,
not independent verification of bets, amounts, winnings or payouts.
Uploaded image EXIF/metadata is stripped before persistence.
"""
from __future__ import annotations

import base64
import binascii
import io
import zipfile
import os
import re
import secrets
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image, ImageOps, UnidentifiedImageError

from . import access

MAX_UPLOAD_BYTES = 3 * 1024 * 1024
MAX_PIXELS = 10_000_000
Image.MAX_IMAGE_PIXELS = MAX_PIXELS
IMAGE_NAME = re.compile(r"^[a-f0-9]{32}\.webp$")
DECISIONS = {"approved", "rejected"}


def _now():
    return datetime.now(timezone.utc).isoformat()


def _folder() -> Path:
    # In production PREDICTOR_DB_PATH lives on the persistent Railway volume.
    return Path(os.getenv("PREDICTOR_WIN_PROOF_DIR") or (access.DB.parent / "win_proofs"))


def connect():
    con = access.connect()
    con.execute("""
        CREATE TABLE IF NOT EXISTS win_proofs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            account_id INTEGER NOT NULL,
            image_name TEXT NOT NULL UNIQUE,
            status TEXT NOT NULL DEFAULT 'pending',
            created_at TEXT NOT NULL,
            reviewed_at TEXT,
            reviewed_by INTEGER,
            CHECK(status IN ('pending','approved','rejected'))
        )
    """)
    # Add an optional label for administrator-curated images while preserving
    # attribution of ordinary member submissions.
    existing = {str(row["name"]) for row in con.execute("PRAGMA table_info(win_proofs)").fetchall()}
    if "caption_override" not in existing:
        con.execute("ALTER TABLE win_proofs ADD COLUMN caption_override TEXT")
    if "contributor_handle" not in existing:
        con.execute("ALTER TABLE win_proofs ADD COLUMN contributor_handle TEXT")
    if "source_type" not in existing:
        con.execute("ALTER TABLE win_proofs ADD COLUMN source_type TEXT")
    con.execute("CREATE INDEX IF NOT EXISTS win_proofs_public_idx ON win_proofs(status, reviewed_at DESC, id DESC)")
    con.execute("CREATE INDEX IF NOT EXISTS win_proofs_owner_idx ON win_proofs(account_id, created_at DESC)")
    con.commit()
    return con


def _decode_image(image_base64: str) -> bytes:
    if not isinstance(image_base64, str) or len(image_base64) > 4_250_000:
        raise ValueError("The screenshot exceeds 3 MB.")
    if "," in image_base64:
        prefix, image_base64 = image_base64.split(",", 1)
        if prefix.lower() not in ("data:image/jpeg;base64", "data:image/png;base64", "data:image/webp;base64"):
            raise ValueError("Upload a PNG, JPEG, or WebP screenshot.")
    try:
        original = base64.b64decode(image_base64, validate=True)
    except (ValueError, binascii.Error):
        raise ValueError("The screenshot could not be read.")
    if not original or len(original) > MAX_UPLOAD_BYTES:
        raise ValueError("Upload a screenshot no larger than 3 MB.")

    try:
        with Image.open(io.BytesIO(original)) as source:
            if source.format not in ("PNG", "JPEG", "WEBP"):
                raise ValueError("Only PNG, JPEG, and WebP screenshots are allowed.")
            w, h = source.size
            if w < 100 or h < 100 or w * h > MAX_PIXELS:
                raise ValueError("Screenshot dimensions are not supported.")
            # Re-encode to a non-active image format, remove EXIF and ancillary data.
            converted = ImageOps.exif_transpose(source).convert("RGB")
            output = io.BytesIO()
            converted.save(output, format="WEBP", quality=82, method=4)
            converted.close()
            return output.getvalue()
    except (UnidentifiedImageError, OSError, Image.DecompressionBombError):
        raise ValueError("Please upload a valid PNG, JPEG, or WebP screenshot.")


def submit(account_id: int, image_base64: str, consent: bool) -> int:
    if consent is not True:
        raise ValueError("Confirm that the screenshot is yours and that you consent to public display if approved.")
    sanitized = _decode_image(image_base64)
    con = connect()
    filename = secrets.token_hex(16) + ".webp"
    filepath = _folder() / filename
    try:
        con.execute("BEGIN IMMEDIATE")
        pending = con.execute(
            "SELECT COUNT(*) FROM win_proofs WHERE account_id=? AND status='pending'",
            (account_id,),
        ).fetchone()[0]
        submitted_today = con.execute(
            "SELECT COUNT(*) FROM win_proofs WHERE account_id=? AND created_at>=?",
            (account_id, datetime.now(timezone.utc).date().isoformat()),
        ).fetchone()[0]
        if pending >= 3 or submitted_today >= 5:
            raise ValueError("Submission limit reached. Review or remove existing screenshots before posting more.")
        filepath.parent.mkdir(parents=True, exist_ok=True)
        # Random server filename; user input never becomes a path component.
        with filepath.open("xb") as target:
            target.write(sanitized)
        cur = con.execute(
            "INSERT INTO win_proofs(account_id,image_name,status,created_at) VALUES (?,?,?,?)",
            (account_id, filename, "pending", _now()),
        )
        con.commit()
        return int(cur.lastrowid)
    except Exception:
        con.rollback()
        filepath.unlink(missing_ok=True)
        raise
    finally:
        con.close()



def import_curated_archive(admin_id: int, archive_base64: str, redaction_confirmed: bool,
                           attributions: dict | None = None) -> int:
    """Import reviewed owner-submitted screenshots from a small ZIP.

    Public captions explicitly attribute curated screenshots to the site owner.
    The admin explicitly confirms the screenshots have been privacy-cropped.
    """
    if redaction_confirmed is not True:
        raise ValueError("Confirm that all screenshots hide account balances, bet IDs, and personal information.")
    if not isinstance(archive_base64, str) or len(archive_base64) > 14_000_000:
        raise ValueError("The ZIP must be 10 MB or smaller.")
    if archive_base64.startswith("data:"):
        prefix, sep, archive_base64 = archive_base64.partition(",")
        if not sep or prefix.lower() not in ("data:application/zip;base64", "data:application/x-zip-compressed;base64"):
            raise ValueError("Upload a ZIP archive.")
    try:
        raw = base64.b64decode(archive_base64, validate=True)
    except (ValueError, binascii.Error) as exc:
        raise ValueError("The ZIP could not be read.") from exc
    if len(raw) > 10 * 1024 * 1024:
        raise ValueError("The ZIP must be 10 MB or smaller.")
    try:
        with zipfile.ZipFile(io.BytesIO(raw), "r") as archive:
            images = [info for info in archive.infolist()
                      if not info.is_dir() and Path(info.filename).suffix.lower() in (".png", ".jpg", ".jpeg", ".webp")]
            if not 1 <= len(images) <= 25:
                raise ValueError("Include 1 to 25 PNG, JPEG, or WebP screenshots.")
            if any(info.file_size > MAX_UPLOAD_BYTES for info in images):
                raise ValueError("Every screenshot must be 3 MB or smaller.")
            sanitized = []
            attributions = attributions or {}
            if not isinstance(attributions, dict):
                raise ValueError("Invalid screenshot attributions.")
            names = {info.filename for info in images}
            if any(name not in names for name in attributions):
                raise ValueError("Attributions must refer to images in this ZIP.")
            for info in images:
                with archive.open(info) as source:
                    data = source.read(MAX_UPLOAD_BYTES + 1)
                if len(data) > MAX_UPLOAD_BYTES:
                    raise ValueError("Every screenshot must be 3 MB or smaller.")
                handle = str(attributions.get(info.filename, "")).strip().lstrip("@").lower()
                # Only assign real contributor labels when the administrator
                # explicitly maps the actual screenshot filename to its source.
                if handle and (len(handle)>32 or not all(c.isalnum() or c=="_" for c in handle)
                               or handle not in {"king","unknown","notorious"}):
                    raise ValueError("Use only confirmed contributor handles: king, unknown or notorious.")
                sanitized.append((_decode_image(base64.b64encode(data).decode("ascii")),handle))
    except (zipfile.BadZipFile, RuntimeError, OSError) as exc:
        raise ValueError("Upload a valid ZIP containing screenshot images.") from exc
    con = connect()
    created = []
    try:
        con.execute("BEGIN IMMEDIATE")
        folder = _folder()
        folder.mkdir(parents=True, exist_ok=True)
        for image, handle in sanitized:
            name = secrets.token_hex(16) + ".webp"
            path = folder / name
            with path.open("xb") as dest:
                dest.write(image)
            created.append(path)
            con.execute(
                """INSERT INTO win_proofs
                (account_id, image_name, status, created_at, reviewed_at, reviewed_by, caption_override,
                 contributor_handle, source_type)
                VALUES (?, ?, 'approved', ?, ?, ?, ?, ?, ?)""",
                (admin_id, name, _now(), _now(), admin_id,
                 ("Submitted by @"+handle) if handle else "Owner-submitted betting result",
                 handle or None, "whatsapp" if handle else "owner"),
            )
        con.commit()
        return len(created)
    except Exception:
        con.rollback()
        for path in created:
            path.unlink(missing_ok=True)
        raise
    finally:
        con.close()


def _item(row):
    return {
        "id": int(row["id"]),
        "username": (str(row["contributor_handle"]) if row["contributor_handle"]
                     else str(row["username"])),
        "source_type": (str(row["source_type"]) if row["source_type"] else
                        ("owner" if str(row["username"]).lower()=="admin" else "member")),
        "caption": (str(row["caption_override"]).strip() if row["caption_override"] else
                    "Owner-submitted betting result" if str(row["username"]).lower()=="admin"
                    else "Submitted by @" + str(row["username"])),
        "status": str(row["status"]),
        "created_at": str(row["created_at"]),
        "image_url": f"/api/win-proofs/{int(row['id'])}/image",
    }


def public_approved_count():
    """Count all approved public screenshots, not just the paginated gallery."""
    con=connect()
    try:
        return int(con.execute("""
            SELECT COUNT(*) FROM win_proofs p
            JOIN accounts a ON a.id=p.account_id AND a.status='active'
            WHERE p.status='approved'
        """).fetchone()[0])
    finally:
        con.close()


def public_gallery(limit=25):
    con = connect()
    try:
        rows = con.execute("""
            SELECT p.*, a.username FROM win_proofs p
            JOIN accounts a ON a.id=p.account_id AND a.status='active'
            WHERE p.status='approved'
            ORDER BY p.reviewed_at DESC, p.id DESC LIMIT ?
        """, (max(1, min(int(limit), 40)),)).fetchall()
        return [_item(r) for r in rows]
    finally:
        con.close()



def featured_community(limit=4):
    """Latest approved genuine community screenshots, excluding owner originals.

    Prefer a distinct actual contributor per card; fill remaining slots with
    other latest approved screenshots. New moderation approvals replace older
    featured images automatically. No user-submitted title is fabricated.
    """
    take=max(1,min(int(limit),6))
    con=connect()
    try:
        rows=con.execute("""
            SELECT p.*,a.username FROM win_proofs p
            JOIN accounts a ON a.id=p.account_id AND a.status='active'
            WHERE p.status='approved'
              AND (
                 (p.source_type='member' AND lower(a.username)<>'admin')
                 OR (p.source_type='whatsapp'
                     AND p.contributor_handle IS NOT NULL
                     AND trim(p.contributor_handle)<>'')
                 OR (p.source_type IS NULL AND lower(a.username)<>'admin')
              )
            ORDER BY p.reviewed_at DESC,p.id DESC
            LIMIT 100
        """).fetchall()
        unique,extras,seen=[],[],set()
        for row in rows:
            user=(str(row["contributor_handle"]) if row["contributor_handle"]
                  else str(row["username"])).casefold()
            if user not in seen:
                seen.add(user)
                unique.append(row)
            else:
                extras.append(row)
        chosen=(unique+extras)[:take]
        return [_item(row) for row in chosen]
    finally:
        con.close()

def mine(account_id: int):
    con = connect()
    try:
        rows = con.execute("""
            SELECT p.*,a.username FROM win_proofs p
            JOIN accounts a ON a.id=p.account_id
            WHERE p.account_id=? ORDER BY p.id DESC LIMIT 100
        """, (account_id,)).fetchall()
        return [_item(r) for r in rows]
    finally:
        con.close()


def mine_counts(account_id: int):
    """Count all of a member's submissions without the 100-item history cap."""
    con=connect()
    try:
        rows=con.execute("""
            SELECT status,COUNT(*) AS count FROM win_proofs
            WHERE account_id=? GROUP BY status
        """,(account_id,)).fetchall()
        counts={"pending":0,"approved":0,"rejected":0}
        for row in rows:
            if row["status"] in counts:
                counts[row["status"]]=int(row["count"])
        counts["total"]=sum(counts.values())
        return counts
    finally:
        con.close()


def admin_page(status="pending", page=1, per_page=12):
    """Bounded admin-only moderation queue; reviewed proofs remain searchable.

    Count separately from pagination, so pending workload and archive sizes
    remain correct after years of uploads. No proof is deleted automatically.
    """
    if status not in ("all", "pending", "approved", "rejected"):
        raise ValueError("Invalid proof status.")
    try:
        page=int(page)
        per_page=int(per_page)
    except (TypeError, ValueError) as exc:
        raise ValueError("Invalid pagination.") from exc
    if page < 1 or not 1 <= per_page <= 24:
        raise ValueError("Invalid pagination.")
    con = connect()
    try:
        counts={"pending":0,"approved":0,"rejected":0}
        for row in con.execute("""
            SELECT p.status,COUNT(*) AS total
            FROM win_proofs p
            JOIN accounts a ON a.id=p.account_id
            GROUP BY p.status
        """):
            if row["status"] in counts:
                counts[row["status"]]=int(row["total"])
        counts["all"]=sum(counts.values())
        total=counts[status]
        page_count=max(1,(total+per_page-1)//per_page)
        # Clamp an outdated page after an approval/rejection. For a
        # newly reduced queue, respond with the actual last page.
        page=min(page,page_count)
        where="" if status=="all" else "WHERE p.status=?"
        params=[] if status=="all" else [status]
        rows=con.execute(f"""
            SELECT p.*,a.username FROM win_proofs p
            JOIN accounts a ON a.id=p.account_id
            {where}
            ORDER BY CASE WHEN p.status='pending' THEN 0 ELSE 1 END,
                     p.id DESC
            LIMIT ? OFFSET ?
        """, (*params,per_page,(page-1)*per_page)).fetchall()
        return {
            "items":[_item(row) for row in rows],
            "status":status,
            "page":page,
            "per_page":per_page,
            "pages":page_count,
            "total":total,
            "counts":counts,
        }
    finally:
        con.close()


def admin_list(status="all"):
    """Legacy internal helper retained for existing integrations/tests."""
    if status not in ("all", "pending", "approved", "rejected"):
        raise ValueError("Invalid proof status.")
    con=connect()
    try:
        where="" if status=="all" else "WHERE p.status=?"
        params=[] if status=="all" else [status]
        rows=con.execute(f"""
            SELECT p.*,a.username FROM win_proofs p
            JOIN accounts a ON a.id=p.account_id
            {where} ORDER BY CASE WHEN p.status='pending' THEN 0 ELSE 1 END,
            p.id DESC LIMIT 200
        """,params).fetchall()
        return [_item(row) for row in rows]
    finally:
        con.close()


def review(proof_id: int, decision: str, admin_id: int):
    if decision not in DECISIONS:
        raise ValueError("Choose approved or rejected.")
    con = connect()
    try:
        changed = con.execute(
            "UPDATE win_proofs SET status=?,reviewed_at=?,reviewed_by=? WHERE id=?",
            (decision, _now(), admin_id, proof_id),
        ).rowcount
        if not changed:
            raise ValueError("Win proof not found.")
        con.commit()
    finally:
        con.close()


def delete_own(proof_id: int, account_id: int):
    con = connect()
    try:
        row = con.execute(
            "SELECT image_name FROM win_proofs WHERE id=? AND account_id=?", (proof_id, account_id)
        ).fetchone()
        if not row:
            raise ValueError("Win proof not found.")
        con.execute("DELETE FROM win_proofs WHERE id=? AND account_id=?", (proof_id, account_id))
        con.commit()
        if IMAGE_NAME.fullmatch(str(row["image_name"])):
            (_folder() / str(row["image_name"])).unlink(missing_ok=True)
    finally:
        con.close()


def image_path(proof_id: int, viewer_id: int | None = None, is_admin: bool = False) -> Path | None:
    con = connect()
    try:
        row = con.execute("""
            SELECT p.account_id, p.image_name, p.status, a.status AS account_status
            FROM win_proofs p
            JOIN accounts a ON a.id=p.account_id
            WHERE p.id=?
        """, (proof_id,)).fetchone()
        if row is None:
            return None
        if row["status"] == "approved" and row["account_status"] != "active" and not is_admin:
            return None
        if row["status"] != "approved" and not (is_admin or viewer_id == row["account_id"]):
            return None
        name = str(row["image_name"])
        if not IMAGE_NAME.fullmatch(name):
            return None
        path = _folder() / name
        return path if path.is_file() else None
    finally:
        con.close()
