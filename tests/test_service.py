"""Tests for the YouTubeSummarizerService module."""

# Unit tests deliberately exercise private processing and normalization helpers.
# pylint: disable=protected-access

import unittest
from tempfile import TemporaryDirectory
from unittest.mock import MagicMock, patch

import requests
from yt_dlp.utils import DownloadError

from yt_summarizer.llm import EXECUTIVE_SUMMARY_CHAR_LIMIT
from yt_summarizer.model import YouTubeVideo
from yt_summarizer.okf import Client as OKFClient
from yt_summarizer.service import YouTubeSummarizerService


class TestYouTubeSummarizerService(unittest.TestCase):
    """Tests for the YouTubeSummarizerService class."""

    def setUp(self):
        """Set up test fixtures."""
        self.mock_notion_client = MagicMock()
        self.mock_youtube_client = MagicMock()
        self.mock_llm_client = MagicMock()
        self.service = YouTubeSummarizerService(
            token="mock_token",
            notion_db_id="mock_db_id",
            model="mock_model",
            api_base="mock_api_base",
        )

    @patch("yt_summarizer.service.NotionClient.get_page_properties_from_database")
    @patch("yt_summarizer.service.logger")
    def test_process_videos_logs_info(self, mock_logger, mock_get_page_properties):
        """Test that processing videos logs the expected info message."""
        mock_get_page_properties.return_value = []
        self.service.get_videos_from_notion_db()
        mock_logger.info.assert_called_with("Successfully processed %d videos", 0)

    def test_generate_playlist_summary_reduces_summaries_in_chunks_of_25(self):
        """Playlist summaries should be reduced in fixed-size chunks before final summary."""
        videos = [
            YouTubeVideo(url=f"https://example.com/{index}", summary=f"summary-{index}")
            for index in range(60)
        ]
        self.service.llm_client = MagicMock()
        self.service.llm_client.generate_executive_summary.side_effect = [
            "chunk-1",
            "chunk-2",
            "chunk-3",
            "final-summary",
        ]

        result = self.service.generate_playlist_summary(videos)

        self.assertEqual("final-summary", result)
        self.assertEqual(
            4, self.service.llm_client.generate_executive_summary.call_count
        )
        self.assertEqual(
            "\n\n".join(f"summary-{index}" for index in range(25)),
            self.service.llm_client.generate_executive_summary.call_args_list[0].args[
                0
            ],
        )
        self.assertEqual(
            "\n\n".join(f"summary-{index}" for index in range(25, 50)),
            self.service.llm_client.generate_executive_summary.call_args_list[1].args[
                0
            ],
        )
        self.assertEqual(
            "\n\n".join(f"summary-{index}" for index in range(50, 60)),
            self.service.llm_client.generate_executive_summary.call_args_list[2].args[
                0
            ],
        )
        self.assertEqual(
            "chunk-1\n\nchunk-2\n\nchunk-3",
            self.service.llm_client.generate_executive_summary.call_args_list[3].args[
                0
            ],
        )

    def test_generate_playlist_summary_returns_empty_when_no_summaries_exist(self):
        """Playlist summary generation should skip the LLM when no summaries are present."""
        videos = [
            YouTubeVideo(url="https://example.com/1", summary=""),
            YouTubeVideo(url="https://example.com/2", summary="   "),
        ]
        self.service.llm_client = MagicMock()

        result = self.service.generate_playlist_summary(videos)

        self.assertEqual("", result)
        self.service.llm_client.generate_executive_summary.assert_not_called()

    def test_generate_playlist_summary_passes_playlist_title_to_llm(self):
        """Playlist title should be passed to executive summary generation."""
        videos = [YouTubeVideo(url="https://example.com/1", summary="summary-1")]
        self.service.llm_client = MagicMock()
        self.service.llm_client.generate_executive_summary.return_value = (
            "final-summary"
        )

        result = self.service.generate_playlist_summary(
            videos, playlist_title="Engineering Leadership"
        )

        self.assertEqual("final-summary", result)
        self.service.llm_client.generate_executive_summary.assert_called_once_with(
            "summary-1", playlist_title="Engineering Leadership"
        )

    def test_generate_playlist_summary_truncates_to_updated_limit(self):
        """Executive summaries should be capped to the configured character limit."""
        videos = [YouTubeVideo(url="https://example.com/1", summary="summary-1")]
        self.service.llm_client = MagicMock()
        self.service.llm_client.generate_executive_summary.return_value = "x" * (
            EXECUTIVE_SUMMARY_CHAR_LIMIT + 50
        )

        result = self.service.generate_playlist_summary(videos)

        self.assertEqual(EXECUTIVE_SUMMARY_CHAR_LIMIT, len(result))
        self.assertTrue(result.endswith("..."))

    def test_get_videos_from_notion_db_normalizes_rich_text_fields(self):
        """Notion rich text payloads should be converted into plain strings."""
        self.service.notion_client = MagicMock()
        self.service.notion_client.get_page_properties_from_database.return_value = [
            {
                "ID": "page-1",
                "URL": [
                    {
                        "type": "text",
                        "text": {"content": "https://example.com/video"},
                        "plain_text": "https://example.com/video",
                    }
                ],
                "Title": [
                    {
                        "type": "text",
                        "text": {"content": "Example title"},
                        "plain_text": "Example title",
                    }
                ],
                "Summary": [
                    {
                        "type": "text",
                        "text": {"content": "Example summary"},
                        "plain_text": "Example summary",
                    }
                ],
                "Main points": [
                    {
                        "type": "text",
                        "text": {"content": "- point"},
                        "plain_text": "- point",
                    }
                ],
            }
        ]

        videos = self.service.get_videos_from_notion_db()

        self.assertEqual(1, len(videos))
        self.assertEqual("https://example.com/video", videos[0].url)
        self.assertEqual("Example title", videos[0].title)
        self.assertEqual("Example summary", videos[0].summary)
        self.assertEqual("- point", videos[0].main_points)

    def _summarized_video(self, has_video: bool) -> YouTubeVideo:
        """Build a video that already has a summary and configure filesystem presence."""
        video = YouTubeVideo(
            url="https://example.com/video1",
            title="Video 1",
            summary="Existing summary",
            main_points="| # | Main point |\n| -: | - |\n| 1 | point 1 |",
        )
        self.service.okf_client = MagicMock()
        self.service.okf_client.has_video.return_value = has_video
        self.service.youtube_client = MagicMock()
        self.service.llm_client = MagicMock()
        return video

    def test_upsert_video_skips_processing_when_already_summarized(self):
        """Summarized videos skip processing and are written only if missing."""
        for has_video in (True, False):
            with self.subTest(has_video=has_video):
                video = self._summarized_video(has_video=has_video)

                result = self.service.upsert_video(video, playlist_title="K8s")

                self.assertEqual(video.summary, result.summary)
                self.service.youtube_client.get_video_transcript.assert_not_called()
                self.service.llm_client.summarize.assert_not_called()
                self.service.llm_client.get_main_points.assert_not_called()
                if has_video:
                    self.service.okf_client.write_video.assert_not_called()
                else:
                    self.service.okf_client.write_video.assert_called_once_with(
                        video, playlist_title="K8s"
                    )

    @patch(
        "yt_summarizer.youtube.requests.Session.post",
        side_effect=requests.ConnectionError(),
    )
    @patch("yt_summarizer.youtube.yt_dlp.YoutubeDL")
    def test_upsert_refreshes_only_available_okf_stats(
        self, mock_youtube_dl, _mock_post
    ):
        """Public counts round-trip without regenerating content or writing Notion."""
        video = YouTubeVideo(
            url="https://www.youtube.com/watch?v=abcdefghijk",
            title="Demo",
            summary="Existing summary.",
            main_points="- Point",
            youtube_stats={"view_count": 5, "like_count": 1},
        )
        extract = mock_youtube_dl.return_value.__enter__.return_value.extract_info
        extract.side_effect = [
            {"view_count": 42, "like_count": 0},
            {"view_count": 43, "like_count": None},
            DownloadError("Unavailable"),
        ]
        self.service.llm_client = MagicMock()
        self.service.notion_client = MagicMock()
        with TemporaryDirectory() as output_dir:
            store = self.service.okf_client = OKFClient(output_dir)
            store.write_video(video)
            for expected_views in (42, 43, 43):
                result = self.service.upsert_video(store.get_videos()[0])
                self.assertEqual(
                    {"view_count": expected_views, "like_count": 0},
                    store.get_video(result).youtube_stats,
                )
                self.assertEqual(video.summary, result.summary)

        extract.assert_called_with(
            video.url, download=False, ie_key="Youtube", process=False
        )
        self.service.llm_client.summarize.assert_not_called()
        self.service.llm_client.get_main_points.assert_not_called()
        self.assertEqual([], self.service.notion_client.mock_calls)

    @patch("yt_summarizer.youtube.requests.Session.post")
    @patch("yt_summarizer.youtube.yt_dlp.YoutubeDL")
    def test_update_metrics_changes_only_views_and_preserves_failed_notes(
        self, mock_youtube_dl, mock_post
    ):
        """Metrics refreshes preserve likes and all content, even on failure."""
        video = YouTubeVideo(
            url="https://www.youtube.com/watch?v=abcdefghijk",
            title="Demo",
            summary="Existing summary.",
            main_points="- Point",
            youtube_stats={"view_count": 5, "like_count": 1},
        )
        self.service.llm_client = MagicMock()
        self.service.notion_client = MagicMock()
        with TemporaryDirectory() as output_dir:
            store = self.service.okf_client = OKFClient(output_dir)
            path = store.write_video(video)
            before = path.read_text(encoding="utf-8")
            mock_post.return_value.text = (
                '{"videoPrimaryInfoRenderer":{},"originalViewCount":"42",'
                '"expandedLikeCountIfIndifferent":{"content":"99"}}'
            )

            self.assertEqual((1, 0), self.service.update_youtube_stats())
            after = path.read_text(encoding="utf-8")
            self.assertEqual(before.replace("view_count: 5", "view_count: 42"), after)

            mock_post.return_value.text = (
                '{"videoPrimaryInfoRenderer":{},"originalViewCount":"0"}'
            )
            self.assertEqual((1, 0), self.service.update_youtube_stats())
            self.assertEqual(after, path.read_text(encoding="utf-8"))

            mock_post.return_value.text = (
                '{"videoPrimaryInfoRenderer":{},'
                '"expandedLikeCountIfIndifferent":{"content":"100"}}'
            )
            self.assertEqual((0, 1), self.service.update_youtube_stats())
            self.assertEqual(after, path.read_text(encoding="utf-8"))

        mock_youtube_dl.assert_not_called()
        self.assertEqual([], self.service.llm_client.mock_calls)
        self.assertEqual([], self.service.notion_client.mock_calls)

    def test_update_metrics_caps_requests_before_scheduling(self):
        """Failed requests consume the cap too; omitted limits process all notes."""
        for limit in (None, 1, 2, 10):
            with self.subTest(limit=limit), TemporaryDirectory() as output_dir:
                store = self.service.okf_client = OKFClient(output_dir)
                paths = [
                    store.write_video(
                        YouTubeVideo(
                            url=f"https://www.youtube.com/watch?v=video{index}",
                            title=f"Video {index}",
                            summary="Summary",
                        )
                    )
                    for index in range(3)
                ]
                before = [path.read_text(encoding="utf-8") for path in paths]
                self.service.youtube_client = MagicMock()
                fetch = self.service.youtube_client.get_video_stats
                fetch.side_effect = [{}, {"view_count": 42}, {"view_count": 43}]
                expected = min(limit or 3, 3)

                self.assertEqual(
                    (expected - 1, 1),
                    self.service.update_youtube_stats(max_requests=limit),
                )
                self.assertEqual(expected, fetch.call_count)
                for path, content in zip(paths[expected:], before[expected:]):
                    self.assertEqual(content, path.read_text(encoding="utf-8"))

    def test_process_video_enriches_a_copy_of_incomplete_video(self):
        """Missing metadata and analysis should be fetched without mutating input."""
        video = YouTubeVideo(url="https://example.com/video")
        self.service.youtube_client = MagicMock()
        self.service.youtube_client.get_video_title.return_value = "Video title"
        self.service.youtube_client.get_video_transcript.return_value = "Transcript"
        self.service.llm_client = MagicMock()
        self.service.llm_client.summarize.return_value = "Summary"
        self.service.llm_client.get_main_points.return_value = "- Point"

        result = self.service._process_video(video)

        self.assertIsNot(video, result)
        self.assertEqual("Video title", result.title)
        self.assertEqual("Summary", result.summary)
        self.assertEqual("- Point", result.main_points)
        self.assertEqual("", video.title)
        self.assertEqual("", video.summary)
        self.service.youtube_client.get_video_transcript.assert_called_once_with(
            url=video.url
        )

    def test_process_video_only_generates_missing_analysis(self):
        """Existing summary text should be preserved when only main points are missing."""
        video = YouTubeVideo(
            url="https://example.com/video",
            title="Video title",
            summary="Existing summary",
        )
        self.service.youtube_client = MagicMock()
        self.service.youtube_client.get_video_transcript.return_value = "Transcript"
        self.service.llm_client = MagicMock()
        self.service.llm_client.get_main_points.return_value = "- Point"

        result = self.service._process_video(video)

        self.assertEqual("Existing summary", result.summary)
        self.assertEqual("- Point", result.main_points)
        self.service.youtube_client.get_video_title.assert_not_called()
        self.service.llm_client.summarize.assert_not_called()
        self.service.llm_client.get_main_points.assert_called_once_with("Transcript")

    def test_process_video_keeps_unavailable_transcript_without_llm_calls(self):
        """A missing transcript should leave summary and points unchanged."""
        video = YouTubeVideo(
            url="https://example.com/video",
            title="Video title",
        )
        self.service.youtube_client = MagicMock()
        self.service.youtube_client.get_video_transcript.return_value = ""
        self.service.llm_client = MagicMock()

        result = self.service._process_video(video)

        self.assertEqual("", result.summary)
        self.assertEqual("", result.main_points)
        self.service.llm_client.summarize.assert_not_called()
        self.service.llm_client.get_main_points.assert_not_called()

    def test_fetch_with_retries_retries_expected_errors(self):
        """Transient fetch errors should retry and return the first successful result."""
        fetch = MagicMock(side_effect=[OSError("temporary"), "transcript"])

        result = self.service._fetch_with_retries(fetch, "video", retries=3)

        self.assertEqual("transcript", result)
        self.assertEqual(2, fetch.call_count)
        fetch.assert_called_with("video")

    def test_fetch_with_retries_returns_none_after_final_failure(self):
        """Exhausted retries should return None rather than raise."""
        fetch = MagicMock(side_effect=ValueError("invalid"))

        result = self.service._fetch_with_retries(fetch, retries=2)

        self.assertIsNone(result)
        self.assertEqual(2, fetch.call_count)

    @patch("yt_summarizer.service.yt_dlp.YoutubeDL")
    def test_get_videos_from_playlist_maps_flat_entries(self, mock_youtube_dl):
        """Playlist entries should become video models with watch URLs."""
        downloader = mock_youtube_dl.return_value.__enter__.return_value
        downloader.extract_info.return_value = {
            "title": "Playlist",
            "entries": [{"id": "abc123", "title": "Video title"}],
        }

        result = self.service.get_videos_from_playlist("https://example.com/playlist")

        self.assertEqual("Playlist", result["title"])
        self.assertEqual(
            YouTubeVideo(
                url="https://www.youtube.com/watch?v=abc123", title="Video title"
            ),
            result["videos"][0],
        )
        downloader.extract_info.assert_called_once_with(
            "https://example.com/playlist", download=False
        )

    def test_normalize_notion_text_handles_alternate_payloads(self):
        """Notion text normalization should handle content, scalar, and null values."""
        self.assertEqual(
            "firstsecond",
            self.service._normalize_notion_text(
                [
                    {"text": {"content": "first"}},
                    {"plain_text": "second"},
                    "ignored",
                ]
            ),
        )
        self.assertEqual("42", self.service._normalize_notion_text(42))
        self.assertEqual("", self.service._normalize_notion_text(None))


if __name__ == "__main__":
    unittest.main()
