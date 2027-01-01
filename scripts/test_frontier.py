import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import frontier


class FrontierTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.out = self.root / "packet"
        self.doc = frontier.packet("388")
        frontier.save(self.doc, self.out)
        family = self.doc["families"]["388"]
        self.name, self.item = next(iter(family["checks"].items()))
        self.symbol = self.item["declaration"]
        self.cfg = self.root / "ComparatorChallenges" / (self.name + ".json")
        self.cfg.parent.mkdir()
        self.cfg.write_text(json.dumps({
            "challenge_module": "ComparatorChallenges." + self.name,
            "solution_module": self.item["solution_module"],
            "theorem_names": [self.symbol], "definition_names": [],
            "permitted_axioms": ["propext", "Quot.sound", "Classical.choice"],
            "enable_nanoda": False,
        }))

    def test_unselected_checks_and_snapshot(self):
        self.assertEqual(list(self.doc["families"]), ["388", "389", "390", "391"])
        self.assertEqual([len(f["checks"]) for f in self.doc["families"].values()], [1, 4, 1, 1])
        workflow = (frontier.ROOT / ".github/workflows/frontier.yml").read_text()
        self.assertIn("ref: " + self.doc["upstream"], workflow)
        for family in self.doc["families"].values():
            self.assertEqual(family["domain_review"], "pending")
            self.assertTrue(family["outstanding"])
            for item in family["checks"].values():
                self.assertIsNone(item["observed_axioms"])
                self.assertEqual(set(item["stages"].values()), {"unrun"})

    def test_mismatched_config(self):
        cfg = json.loads(self.cfg.read_text())
        cfg["permitted_axioms"].append("sorryAx")
        self.cfg.write_text(json.dumps(cfg))
        with self.assertRaises(ValueError):
            frontier.configuration(self.name, self.item, self.root, self.out)

    @patch("frontier.run_command")
    def test_comparator_failure(self, run):
        run.side_effect = subprocess.CalledProcessError(1, "comparator")
        self.assertFalse(frontier.execute(self.name, self.item, self.root, self.out))
        self.assertEqual(self.item["stages"]["comparator"], "failed")
        self.assertEqual(self.item["stages"]["statement_and_axioms"], "unrun")

    def test_missing_duplicate_unexpected_and_extra_axioms(self):
        report = f"'{self.symbol}' depends on axioms: [propext]\n"
        for log in ["", 2 * report, report.replace(self.symbol, "Other"),
                    report.replace("propext", "sorryAx")]:
            with self.assertRaises(ValueError):
                frontier.record_axioms(self.item, log)
        self.assertEqual(self.item["observed_axioms"], ["sorryAx"])

    @patch("frontier.run_command")
    def test_empty_comparator_log_never_passes(self, run):
        run.side_effect = lambda cwd, log, cmd: log.write_text("")
        self.assertFalse(frontier.execute(self.name, self.item, self.root, self.out))
        self.assertEqual(self.item["stages"]["comparator"], "failed")
        self.assertEqual(self.item["stages"]["statement_and_axioms"], "unrun")

    @patch("frontier.run_command")
    def test_machine_pass_never_resolves_domain_review(self, run):
        run.side_effect = lambda cwd, log, cmd: log.write_text(
            "Your solution is okay!\n" if "comparator" in cmd else
            f"{self.symbol} : True\n'{self.symbol}' depends on axioms: [propext]\n")
        self.assertTrue(frontier.execute(self.name, self.item, self.root, self.out))
        self.assertEqual(self.item["observed_axioms"], ["propext"])
        self.assertEqual(self.doc["families"]["388"]["domain_review"], "pending")
        self.assertTrue(self.doc["families"]["388"]["outstanding"])


if __name__ == "__main__":
    unittest.main()
