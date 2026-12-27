import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from click.testing import CliRunner

from cspt.cli import cspt_cli


class BadgeJsonTests(unittest.TestCase):
    def setUp(self):
        self.runner = CliRunner()

    def test_appended_exports_suggest_overwriting_the_file(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "badges.json"
            path.write_text("[]\n[]\n")
            for command in ("progressreport", "badgecounts", "earlybonus", "prfixlist"):
                with self.subTest(command=command):
                    result = self.runner.invoke(cspt_cli, [command, str(path)])
                    self.assertEqual(result.exit_code, 1)
                    self.assertIn("Extra data", result.output)
                    self.assertIn("> badges.json", result.output)
                    self.assertIn(">>", result.output)
            self.assertEqual(path.read_text(), "[]\n[]\n")

    def test_other_invalid_json_shows_location_without_append_hint(self):
        result = self.runner.invoke(cspt_cli, ["progressreport", "-"], input="[")
        self.assertEqual(result.exit_code, 1)
        self.assertIn("line 1 column 2", result.output)
        self.assertNotIn(">>", result.output)

    def test_single_export_still_works(self):
        result = self.runner.invoke(cspt_cli, ["progressreport", "-"], input="[]\n")
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertIn("There are no approved badges", result.output)
