import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


class TestReflectionsRepo(unittest.TestCase):
    def test_required_files_exist(self) -> None:
        required = [
            "README.md",
            "LICENSE",
            "config/default.toml",
            "docker/Dockerfile",
            "docker/compose.yaml",
            "docs/guide.md",
            "docs/assets/livive-banner.png",
        ]
        for rel in required:
            self.assertTrue((ROOT / rel).exists(), f"Missing {rel}")

    def test_config_accounts_exist(self) -> None:
        config_text = (ROOT / "config/default.toml").read_text()
        accounts = re.findall(r'"(2026-[^"]+\.md)"', config_text)
        self.assertGreaterEqual(len(accounts), 3)
        for account in accounts:
            self.assertTrue((ROOT / account).is_file(), f"Missing account {account}")


if __name__ == "__main__":
    unittest.main()
