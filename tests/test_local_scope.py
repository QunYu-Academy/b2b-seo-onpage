"""Use a temporary adopted workbench. No CMS, credentials or network required."""
from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/b2b-seo-onpage/scripts"))
from fusion_scope import checked_page, checked_scope, verify_for_sync  # noqa: E402
from seo_project import END, INDEX, START  # noqa: E402
from workbench_bridge import Json, records  # noqa: E402


class LocalScope(unittest.TestCase):
    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name).resolve()
        target = root / "planning" / INDEX
        target.parent.mkdir()
        target.write_text("{}")
        (root / "AGENTS.md").write_text(f"{START}\n- SEO project index: [de](<planning/{INDEX}>)\n{END}\n")
        self.reg = (root, target)
        self.marker = root / ".b2b-market.json"
        self.marker.write_text('{"market":"DE","language":"de"}')
        self.path = root / "delta.json"
        project = {"market": "DE", "language": "de", "mode": "simulation", "site_url": "https://werk.example"}
        self.pages: dict[str, Json] = {}
        rows: list[Json] = []
        self.jobs: list[dict[str, str]] = []
        for key, action in (("A", "keep"), ("B", "update"), ("C", "create"), ("D", "create")):
            row: Json = {"id": key, "decision": "skip" if action == "keep" else "build",
                         "seo_eligible": key != "D", "seo_decision": "requested" if key != "D" else "no",
                         "url": f"https://werk.example/{key}", "b": [], "local_demand": []}
            self.pages[key] = row
            rows.append(dict(row, action=action, record="" if action == "create" else "page:" + key))
            if key != "D":
                self.jobs.append({"page_id": key, "issue": "", "cms_record": "", "next_step": "research_and_draft"})
        self.selection: Json = {**project, "revision_id": "rev1", "has_seo_selection": True, "pages": self.pages}
        self.path.write_text(json.dumps({"schema": "b2b-fusion/1", "revision_id": "rev1", "project": project,
                                         "workbench": "planning", "pages": rows}))

    def scope(self, new_only: bool = False) -> Json:
        return checked_scope(self.path, self.reg, self.selection, [j.copy() for j in self.jobs], new_only=new_only)

    def test_rebuild_is_not_new(self) -> None:
        all_pages = self.scope()
        self.assertEqual(all_pages["check_existing"], ["A"])
        self.assertEqual(all_pages["draft_only"], ["B", "C"])
        new = self.scope(True)
        self.assertEqual([r["id"] for r in records(new, "pages")], ["C"])
        self.assertEqual(new["draft_only"], ["C"])
        self.assertEqual(new["check_existing"], [])

    def test_only_current_build_receipt_changes_the_queue(self) -> None:
        receipt = {"status": "built", "origin_revision_id": "old", "evidence": "simulated"}
        self.pages["C"]["progress"] = {"build": receipt}
        self.assertEqual(self.scope(True)["draft_only"], ["C"])
        receipt["origin_revision_id"] = "rev1"
        self.assertEqual(self.scope(True)["check_rebuilt"], ["C"])

    def test_filter_does_not_hide_stale_choice_or_wrong_locale(self) -> None:
        self.pages["A"]["seo_eligible"] = False
        with self.assertRaisesRegex(ValueError, "目标或选择已变"):
            self.scope(True)
        self.pages["A"]["seo_eligible"] = True
        for marker in ('{"market":"ES","language":"de"}', '{"market":"DE","language":"es"}'):
            self.marker.write_text(marker)
            with self.assertRaisesRegex(ValueError, "本项目登记"):
                self.scope(True)

    def test_missing_report_gives_recovery_step(self) -> None:
        self.path.unlink()
        with self.assertRaisesRegex(ValueError, "fusion.py"):
            self.scope()

    def test_sync_rechecks_intake_and_build_evidence(self) -> None:
        workbench = self.reg[1].parent
        with self.assertRaisesRegex(ValueError, "重新运行"):
            verify_for_sync({}, workbench, self.selection)
        pending = checked_page(self.path, self.reg, self.selection, self.pages["C"])
        note: Json = {"page": self.pages["C"], "fusion": pending}
        with self.assertRaisesRegex(ValueError, "只可备稿"):
            verify_for_sync(note, workbench, self.selection)
        self.pages["C"]["progress"] = {"build": {"origin_revision_id": "rev1", "status": "built", "evidence": "ok"}}
        with self.assertRaisesRegex(ValueError, "只可备稿"):
            verify_for_sync(note, workbench, self.selection)
        note["fusion"] = checked_page(self.path, self.reg, self.selection, self.pages["C"])
        verify_for_sync(note, workbench, self.selection)
        self.path.write_text(self.path.read_text().replace("rev1", "rev2"))
        with self.assertRaisesRegex(ValueError, "采用版"):
            verify_for_sync(note, workbench, self.selection)
