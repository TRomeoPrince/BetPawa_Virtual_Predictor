"""Static safeguards for the optional Windows local BPV fallback.

PowerShell is not available on Linux CI, so these checks guard the important
on-disk contract without pretending to execute the Windows launcher.
"""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class WindowsLocalFallbackTests(unittest.TestCase):
    def test_local_launcher_is_loopback_only_and_uses_separate_database(self):
        script=(ROOT/"local/Start-BPVLocal.ps1").read_text(encoding="utf-8")
        self.assertIn("'--host','127.0.0.1'",script)
        self.assertIn("'--port',\"$Port\"",script)
        self.assertIn("PREDICTOR_DB_PATH = Join-Path $Work 'predictor.db'",script)
        self.assertIn("PREDICTOR_SIGNUP_ENABLED = 'true'",script)
        self.assertIn("Start-Process -FilePath $venvPython",script)
        self.assertIn("Chrome application window",script)
        self.assertIn("BPV Local.lnk",script)
        self.assertIn("Get-NetTCPConnection -State Listen -LocalPort $Port",script)
        self.assertNotIn("taskkill",script.lower())
        self.assertNotIn("--host','0.0.0.0",script)

    def test_broken_windows_python_launcher_is_probed_not_trusted(self):
        launcher=(ROOT/"local/Start-BPVLocal.ps1").read_text(encoding="utf-8")
        self.assertIn("function Find-WorkingPython",launcher)
        self.assertIn("'-3.12','-3.11','-3.13','-3'",launcher)
        self.assertIn("Get-Command python.exe -All",launcher)
        self.assertIn("sys.version_info[:2]",launcher)
        self.assertIn("abiflags",launcher)
        self.assertIn("Recovering the incomplete .venv-bpv-local",launcher)
        self.assertIn("Remove-Item -LiteralPath $venvDir",launcher)
        self.assertNotIn("& $launcher.Source -3 -m venv",launcher)
        docs=(ROOT/"LOCAL_FALLBACK_README.md").read_text(encoding="utf-8")
        self.assertIn("python3.13t.exe",docs)
        self.assertIn("raw.githubusercontent.com",docs)
        self.assertIn("without overwriting your data",docs)

    def test_local_storage_and_credentials_are_not_committed(self):
        ignores=(ROOT/".gitignore").read_text(encoding="utf-8")
        for token in (".local-bpv/",".venv-bpv-local/"):
            self.assertIn(token,ignores)
        docs=(ROOT/"LOCAL_FALLBACK_README.md").read_text(encoding="utf-8")
        self.assertIn("separate local SQLite database",docs)
        self.assertIn("not automatically",docs)
        self.assertIn("BACKUP_BPV_LOCAL.bat",docs)

    def test_stop_script_only_terminates_saved_bpv_process(self):
        script=(ROOT/"local/Stop-BPVLocal.ps1").read_text(encoding="utf-8")
        self.assertIn("server.pid",script)
        self.assertIn("backend.main:app",script)
        self.assertIn("Stop-Process -Id $processId",script)
        self.assertNotIn("taskkill",script.lower())

    def test_sqlite_backup_uses_consistent_connection_backup(self):
        backup=(ROOT/"local/Backup-BPVLocal.ps1").read_text(encoding="utf-8")
        self.assertIn("src.backup(dst)",backup)
        self.assertIn("bpv-$stamp.sqlite",backup)
        self.assertIn(".local-bpv\\backups",backup)


if __name__=="__main__":
    unittest.main()
