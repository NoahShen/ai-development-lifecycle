from __future__ import annotations

import re
import unittest
from pathlib import Path

from scripts.validate_workspace import check_links, check_mermaid, markdown_files

SKILL_ROOT = Path(__file__).resolve().parents[1]


class SkillPackageTest(unittest.TestCase):
    def test_frontmatter_and_required_files(self) -> None:
        text = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\n"))
        self.assertIn("\n---\n", text[3:])
        self.assertRegex(text, r"(?m)^name: ai-development-lifecycle$")
        description = re.search(r"(?m)^description: (.+)$", text)
        self.assertIsNotNone(description)
        assert description is not None
        self.assertLessEqual(len(description.group(1)), 60)
        for relative in (
            "README.md",
            "LICENSE",
            "scripts/init_workspace.py",
            "scripts/validate_workspace.py",
            "templates/principal-system-prompt.md",
            "templates/worker-system-prompt.md",
            "templates/reviewer-system-prompt.md",
            "templates/worker-assignment.md",
            "templates/implementation-handoff.md",
            "templates/milestone-acceptance.md",
        ):
            self.assertTrue((SKILL_ROOT / relative).is_file(), relative)

    def test_all_markdown_links_resolve(self) -> None:
        errors: list[str] = []
        for path in markdown_files(SKILL_ROOT):
            check_links(SKILL_ROOT, path, path.read_text(encoding="utf-8"), errors)
        self.assertEqual(errors, [])

    def test_all_mermaid_blocks_have_supported_structure(self) -> None:
        errors: list[str] = []
        count = 0
        for path in markdown_files(SKILL_ROOT):
            count += check_mermaid(path, path.read_text(encoding="utf-8"), errors)
        self.assertEqual(errors, [])
        self.assertGreaterEqual(count, 10)

    def test_no_machine_local_paths_in_rules(self) -> None:
        for path in markdown_files(SKILL_ROOT):
            text = path.read_text(encoding="utf-8")
            self.assertNotIn("/home/ubuntu", text, str(path))
            self.assertNotIn("/tmp/", text, str(path))


if __name__ == "__main__":
    unittest.main()
