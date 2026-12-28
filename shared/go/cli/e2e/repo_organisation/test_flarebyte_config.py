# Shared from Baldrick Reserve (shared/go/cli/e2e/repo_organisation).
# Edit the Reserve copy first, then sync it into consuming repositories.

import re
import unittest

from . import ROOT


class FlarebyteConfigTest(unittest.TestCase):
    def test_config_declares_a_go_cli_and_python_e2e(self):
        path = ROOT / ".gh-flarebyte.cue"
        self.assertTrue(path.is_file(), "Add .gh-flarebyte.cue at the repository root.")
        config = path.read_text(encoding="utf-8")
        for section, fields in {
            "build": {"language": "go", "mode": "binary"},
            "e2e": {"runtime": "python3"},
        }.items():
            block = re.search(rf"(?m)^\s*{section}\s*:\s*\{{([^}}]*)\}}", config)
            with self.subTest(section=section):
                self.assertIsNotNone(block, f"Configure {section} in {path.name}.")
                for field, value in fields.items():
                    self.assertRegex(block[1], rf'\b{field}\s*:\s*"{value}"')
