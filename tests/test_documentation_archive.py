"""Protect BPV's permanent, AI-neutral documentation and recovered Git history."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
PATHS = (
    "README.md",
    "START_HERE.md",
    "HANDOVER.md",
    "report.md",
    "reports/2026-12-01/report.md",
    "history/COMMITS.md",
    "history/PULL_REQUESTS.md",
    "history/PR_SOURCE_COMMITS.md",
)

def document(path):
    return (DOCS / path).read_text(encoding="utf-8")


class PermanentDocumentationTests(unittest.TestCase):
    def test_handover_retains_complete_chronological_history(self):
        s = document("HANDOVER.md")
        self.assertIn("# BPV — Comprehensive Project Handover", s)
        self.assertIn("## 0. Current progress", s)
        self.assertIn("## 45. Scalable Admin Win Proof moderation queue", s)
        self.assertIn("## 53. Instructions to any incoming ChatGPT", s)
        self.assertIn("## 54. Permanent documentation system", s)
        self.assertGreater(len(s), 200_000)
        self.assertIn("docs/reports/2026-12-01/report.md", s)

    def test_dated_report_is_not_only_a_release_summary(self):
        s = document("reports/2026-12-01/report.md")
        self.assertIn("1 December 2026", s)
        self.assertIn("## 1. Executive assessment", s)
        self.assertIn("## 4. Research origins", s)
        self.assertIn("## 16. Architecture", s)
        self.assertIn("## 21. Known issues", s)
        self.assertIn("## 25. Dated documentation milestone", s)
        self.assertGreater(len(s), 45_000)

    def test_main_commits_coverage(self):
        s = document("history/COMMITS.md")
        shas = re.findall(
            r"https://github\.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/([0-9a-f]{40})",
            s,
        )
        self.assertGreaterEqual(len(shas), 278)
        self.assertEqual(len(shas), len(set(shas)))
        self.assertIn("2026-10-01", s)
        self.assertIn("2026-12-01", s)

    def test_every_original_pr_and_source_branch_commit_is_recorded(self):
        p = document("history/PULL_REQUESTS.md")
        original = document("history/PR_SOURCE_COMMITS.md")
        pr_numbers = list(map(int, re.findall(r"(?m)^### \[PR #(\d+)", p)))
        branch_numbers = list(map(int, re.findall(r"(?m)^## PR #(\d+)", original)))
        self.assertEqual(pr_numbers[:110], list(range(1, 111)))
        self.assertEqual(branch_numbers[:110], list(range(1, 111)))
        shas = re.findall(
            r"https://github\.com/TRomeoPrince/BetPawa_Virtual_Predictor/commit/([0-9a-f]{40})",
            original,
        )
        self.assertGreaterEqual(len(shas), 883)
        self.assertGreaterEqual(len(set(shas)), 821)
        self.assertIn("OPEN / UNMERGED", original)
        self.assertIn("CLOSED / NOT MERGED", original)

    def test_every_relative_document_link_resolves(self):
        for name in PATHS:
            with self.subTest(name=name):
                file = DOCS / name
                self.assertTrue(file.is_file())
                for target in re.findall(r"(?<!!)\[[^\]]+\]\(([^)]+)\)", document(name)):
                    if target.startswith(("https://", "http://", "mailto:", "#")):
                        continue
                    resolved = (file.parent / target.split("#", 1)[0]).resolve()
                    self.assertTrue(resolved.is_relative_to(ROOT))
                    self.assertTrue(resolved.is_file(), f"{file}: broken link {target}")

    def test_old_paths_are_linked_to_new_canonical_files(self):
        handover = (ROOT / "CLAUDE_PROJECT_HANDOFF.md").read_text(encoding="utf-8")
        starter = (ROOT / "BPV_CHATGPT_START_HERE.md").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("docs/HANDOVER.md", handover)
        self.assertIn("docs/START_HERE.md", starter)
        self.assertIn("docs/README.md", readme)
        self.assertIn("history/PR_SOURCE_COMMITS.md", document("README.md"))
        self.assertIn("reports/2026-12-01/report.md", document("report.md"))


if __name__ == "__main__":
    unittest.main()
