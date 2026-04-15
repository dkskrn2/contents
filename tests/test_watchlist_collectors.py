from __future__ import annotations

import unittest

from content_automation.watchlist_collectors import (
    extract_candidate_links,
    extract_instagram_content_urls,
    extract_youtube_video_urls,
)


class WatchlistCollectorsTest(unittest.TestCase):
    def test_extract_youtube_video_urls(self) -> None:
        html = """
        <html><body>
        "url":"\\/watch?v=abcdefghijk"
        "url":"\\/watch?v=lmnopqrstuv"
        </body></html>
        """
        urls = extract_youtube_video_urls(html, "https://www.youtube.com/@demo/videos", limit=2)
        self.assertEqual(
            urls,
            [
                "https://www.youtube.com/watch?v=abcdefghijk",
                "https://www.youtube.com/watch?v=lmnopqrstuv",
            ],
        )

    def test_extract_candidate_links_same_domain_only(self) -> None:
        html = """
        <html><body>
        <a href="/blog/post-one">One</a>
        <a href="https://example.com/resources/post-two">Two</a>
        <a href="https://other.com/blog/post-three">Three</a>
        </body></html>
        """
        urls = extract_candidate_links(html, "https://example.com/marketing", limit=5)
        self.assertEqual(
            urls,
            [
                "https://example.com/blog/post-one",
                "https://example.com/resources/post-two",
            ],
        )

    def test_extract_instagram_content_urls_keeps_same_handle_only(self) -> None:
        hrefs = [
            "https://www.instagram.com/alexcattoni/p/DOqmBJikQW_/",
            "https://www.instagram.com/otheraccount/p/SHOULDNOTPASS/",
            "https://www.instagram.com/alexcattoni/p/DUwQIPtkshz/",
            "https://www.instagram.com/reel/CROSSACCOUNT/",
        ]
        urls = extract_instagram_content_urls(hrefs, profile_handle="alexcattoni", mode="post", limit=1)
        self.assertEqual(urls, ["https://www.instagram.com/p/DOqmBJikQW_/"])

    def test_extract_instagram_content_urls_reels_accept_canonical_and_handle_paths(self) -> None:
        hrefs = [
            "https://www.instagram.com/ceo_jin21/reel/DBYejKOO4or/",
            "https://www.instagram.com/reel/C19EDK7yxzS/",
            "https://www.instagram.com/other/reel/SHOULDNOTPASS/",
        ]
        urls = extract_instagram_content_urls(hrefs, profile_handle="ceo_jin21", mode="reel", limit=2)
        self.assertEqual(
            urls,
            [
                "https://www.instagram.com/reel/DBYejKOO4or/",
                "https://www.instagram.com/reel/C19EDK7yxzS/",
            ],
        )


if __name__ == "__main__":
    unittest.main()
