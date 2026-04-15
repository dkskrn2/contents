from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from content_automation.settings import load_settings
from content_automation.watchlist_loader import WatchlistLoader


class WatchlistLoaderTests(unittest.TestCase):
    def test_inspect_instagram_watchlist(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            settings = load_settings(root)
            loader = WatchlistLoader(settings)
            result = loader.inspect(Path("config/watchlists/instagram_watchers.seed.json").resolve(), channel="instagram")
            self.assertGreater(result["count"], 0)
            self.assertTrue(Path(result["export_path"]).exists())


if __name__ == "__main__":
    unittest.main()
