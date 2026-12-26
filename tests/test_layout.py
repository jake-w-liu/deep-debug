"""Check that every installation finds exactly one copy of the skill and that updates arrive."""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = next((ROOT / "skills").glob("*/SKILL.md")).parent


class Layout(unittest.TestCase):
    def test_there_is_one_copy(self):
        """Codex loads none of the copies if several skills have the same name."""
        found = [path.parent for path in ROOT.rglob("SKILL.md") if ".git" not in path.relative_to(ROOT).parts]
        self.assertEqual(found, [SKILL])

    def test_header(self):
        header = (SKILL / "SKILL.md").read_text(encoding="utf-8").split("---\n")[1]
        name, description = re.fullmatch(r'name: (\S+)\ndescription: "?(.+?)"?\n', header).groups()
        self.assertEqual(name, SKILL.name)
        self.assertLessEqual(len(description), 1024)                   # the limit of the agents
        self.assertIn(f"${name}", (SKILL / "agents/openai.yaml").read_text(encoding="utf-8"))

    def test_updates_arrive(self):
        """Claude Code keeps an installed plugin until its version changes. Without a version, every commit counts as a new one."""
        plugin, market = (json.loads((ROOT / ".claude-plugin" / name).read_text(encoding="utf-8")) for name in ("plugin.json", "marketplace.json"))
        entry, = market["plugins"]
        self.assertEqual({plugin["name"], market["name"], entry["name"]}, {SKILL.name})
        self.assertFalse("version" in plugin or "version" in entry)

    def test_the_readme_names_existing_places(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        places = re.findall(r"/tree/main/([\w./-]+)", text) + re.findall(r"\]\(([\w./-]+)\)", text) + re.findall(r"`([\w.-]+/[\w./-]*)`", text)
        self.assertTrue(places)
        for place in places:
            self.assertTrue((ROOT / place).exists(), place)


if __name__ == "__main__":
    unittest.main()
