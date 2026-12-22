"""Startup checks for the BPV Azure App Service container.

The predictor uses SQLite and stores user-submitted proof images beside the
database. On Linux App Service, these files must live under persistent /home
storage. This check deliberately refuses to start with an ephemeral DB path.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path
from urllib.parse import urlparse


def validate_azure_environment(environ=None) -> None:
    env = environ if environ is not None else os.environ

    # Local Docker runs are allowed without Azure-specific settings.
    if not env.get("WEBSITE_SITE_NAME"):
        return

    if env.get("WEBSITES_ENABLE_APP_SERVICE_STORAGE", "").lower() != "true":
        raise RuntimeError(
            "Enable Linux App Service persistent storage by setting "
            "WEBSITES_ENABLE_APP_SERVICE_STORAGE=true."
        )

    db_path = Path(env.get("PREDICTOR_DB_PATH", "/home/data/predictor.db"))
    if not db_path.is_absolute() or not db_path.is_relative_to(Path("/home")):
        raise RuntimeError(
            "PREDICTOR_DB_PATH must be inside persistent /home storage "
            "(recommended: /home/data/predictor.db)."
        )

    db_path.parent.mkdir(parents=True, exist_ok=True)
    if not os.access(db_path.parent, os.W_OK):
        raise RuntimeError(f"Persistent database directory is not writable: {db_path.parent}")

    password = env.get("PREDICTOR_ADMIN_PASSWORD", "")
    if len(password) < 12:
        raise RuntimeError(
            "Set PREDICTOR_ADMIN_PASSWORD to a private password of at least "
            "12 characters before starting BPV."
        )

    public_url = env.get("PREDICTOR_PUBLIC_BASE_URL", "").strip()
    parsed = urlparse(public_url)
    if parsed.scheme != "https" or not parsed.netloc:
        raise RuntimeError(
            "Set PREDICTOR_PUBLIC_BASE_URL to the public HTTPS BPV website URL."
        )


def main() -> int:
    try:
        validate_azure_environment()
    except (RuntimeError, OSError) as exc:
        print(f"AZURE DEPLOYMENT BLOCKED: {exc}", file=sys.stderr, flush=True)
        return 1
    print("Azure deployment preflight succeeded.", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
