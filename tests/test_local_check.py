"""Local-market intake fixtures are synthetic. They do not identify real customers."""
from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "skills" / "b2b-seo-onpage" / "scripts" / "local_check.py"


class MarketIntake(unittest.TestCase):
    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        for name in ("one", "two", "three", "four"):
            (self.root / name).mkdir()

    def call(self, *args: str, code: int = 0) -> str:
        p = subprocess.run([sys.executable, str(SCRIPT), "--project-root", str(self.root), *args],
                           text=True, capture_output=True)
        self.assertEqual(p.returncode, code, p.stderr)
        return p.stdout if code == 0 else p.stderr

    def test_find_only_missing_reports(self) -> None:
        (self.root / ".b2b-market.json").write_text(json.dumps({
            "market": "DE", "language": "de", "产品种子词拓词表": "one", "同行网站名单": "two",
            "竞品排名关键词": "three", "竞品 Top Pages": "four"}))
        (self.root / "one/terms.csv").write_text("Suchbegriff;Volumen\nMaße;\nMasse;0\n1,7 t;10\n")
        (self.root / "two/peers.csv").write_text(
            "Domain,Country,Sprache\nwww.werk.example,DE,de\nmaschinen.example.com,AT,de-DE\nother.de,DE,en\n")
        (self.root / "three/ranks.tsv").write_text(
            "Keyword\tCurrent position\tCurrent URL\tDatabase\nFräsen\t3\thttps://werk.example/a\tDE\n"
            "Drehen\t2\thttps://maschinen.example.com/b\tDE\n", encoding="utf-16")
        (self.root / "four/pages.csv").write_text(
            "URL,Keywords,Traffic,Country\nhttps://werk.example/a,5,0,DE\nhttps://maschinen.example.com/b,5,7,US\n")
        items = json.loads(self.call("--json"))["checks"]
        self.assertEqual([x["rows"] for x in items], [3, 2, 2, 1])
        self.assertFalse(items[2]["missing_hosts"])
        self.assertEqual(items[3]["missing_hosts"], ["maschinen.example.com"])
        self.assertIn("Top Pages", items[3]["how"])
        self.assertIn("ES", self.call("--market", "ES", code=2))

    def test_mixed_reports_do_not_hide_a_gap(self) -> None:
        (self.root / "two/list.txt").write_text("werk.example\n")
        (self.root / "four/not-pages.csv").write_text("Keyword,URL,Position,Keywords\nFräsen,https://werk.example/,2,4\n")
        args = ["--market", "DE", "--language", "de", "--folders", "one", "two", "three", "four"]
        items = json.loads(self.call(*args, "--json"))["checks"]
        self.assertEqual(items[3]["missing_hosts"], ["werk.example"])
        self.assertIn("逐词排名", str(items[3]["warnings"]))
        self.assertIn("Positions", self.call(*args))
        self.assertIn("Top Pages", self.call(*args))
        self.assertIn("目标", self.call(code=2))

    def test_registered_paths_and_market_are_independent_of_language(self) -> None:
        (self.root / "AGENTS.md").write_text("- 01 产品种子词拓词表 — `one/`\n")
        (self.root / "one/us.csv").write_text(
            "Keyword,Country,Language\nexcavación,US,es\nalquiler,España,es\n")
        checks = json.loads(self.call("--market", "US", "--language", "es", "--json"))["checks"]
        self.assertEqual(checks[0]["rows"], 1)
        self.assertEqual(checks[0]["path"], "one")
        self.assertIn("已排除", str(checks[0]["warnings"]))

    def test_no_shared_or_outside_folder(self) -> None:
        for last in ("..", "one"):
            self.call("--market", "DE", "--language", "de", "--folders", "one", "two", "three", last, code=2)
