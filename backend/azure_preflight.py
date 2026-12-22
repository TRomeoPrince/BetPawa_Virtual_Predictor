"""Startup checks for BPV running on a single Azure Linux VM.

BPV uses SQLite in WAL mode. Keep its database on the VM's attached local
managed disk, not on an Azure Files/network share.
"""
from __future__ import annotations
import os
import sys
from pathlib import Path

def validate_azure_environment(environ=None) -> None:
    env = environ if environ is not None else os.environ
    if env.get("BPV_AZURE_VM", "").lower() != "true":
        return
    db_path = Path(env.get("PREDICTOR_DB_PATH", "/var/lib/bpv/data/predictor.db"))
    required_root = Path("/var/lib/bpv/data")
    if db_path != required_root / "predictor.db":
        raise RuntimeError("PREDICTOR_DB_PATH must be /var/lib/bpv/data/predictor.db on the VM's attached managed disk.")
    required_root.mkdir(parents=True, exist_ok=True)
    if not os.access(required_root, os.W_OK):
        raise RuntimeError("The Azure managed-disk data directory is not writable.")
    password = env.get("PREDICTOR_ADMIN_PASSWORD", "")
    if len(password) < 12 or password in {"CHANGE_ME", "CHANGE_ME_NOW"}:
        raise RuntimeError("Set PREDICTOR_ADMIN_PASSWORD to a private password of at least 12 characters before starting BPV.")

def main() -> int:
    try:
        validate_azure_environment()
    except (RuntimeError, OSError) as exc:
        print(f"AZURE VM DEPLOYMENT BLOCKED: {exc}", file=sys.stderr, flush=True)
        return 1
    print("Azure VM deployment preflight succeeded.", flush=True)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
