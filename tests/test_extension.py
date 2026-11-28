import json
from pathlib import Path
import unittest
from urllib.parse import parse_qs, urlsplit
import re

ROOT = Path(__file__).resolve().parents[1]
class ExtensionTests(unittest.TestCase):
    def test_scoped_pinned_service(self):
        manifest = json.loads((ROOT / "qwen-extension.json").read_text())
        self.assertEqual(manifest["name"], "kling")
        self.assertEqual(manifest["displayName"], "Kling")
        self.assertEqual(set(manifest["mcpServers"]), {"kling"})
        mcp = manifest["mcpServers"]["kling"]
        self.assertEqual(mcp["command"], "uvx")
        self.assertEqual(mcp["args"], ["mcp-kling==2026.11.27.0"])
        self.assertEqual(mcp["env"], {"ACEDATACLOUD_API_TOKEN": "${ACEDATACLOUD_KLING_TOKEN}"})
        self.assertEqual(mcp["includeTools"], ['kling_list_models', 'kling_list_actions', 'kling_generate_video', 'kling_generate_video_from_image', 'kling_get_task', 'kling_get_tasks_batch'])
    def test_guides_and_referral_sources(self):
        self.assertTrue((ROOT / "assets/icon.png").read_bytes().startswith(b"\x89PNG"))
        for file in ("README.md", "readme/README_zh_Hans.md", "QWEN.md", "commands/first-use.md"):
            doc = (ROOT / file).read_text()
            expected = "github" if "README" in file else "qwen-code"
            urls = re.findall(r"\]\((https://platform[.]acedata[.]cloud/[^)]+)\)", doc)
            self.assertTrue(urls)
            for url in urls:
                self.assertEqual(parse_qs(urlsplit(url).query), {"utm_source": [expected], "utm_medium": ["referral"], "utm_campaign": ["evergreen"]})
