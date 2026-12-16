"""Tests for the YouTube client module."""

import logging
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from types import SimpleNamespace
from unittest.mock import patch

import pytest
import requests

from yt_summarizer.youtube import Client, parse_next_stats, transcript_languages


class TestYouTubeClient(unittest.TestCase):
    """Tests for the YouTube Client class."""

    def setUp(self):
        """Set up test fixtures."""
        self.mock_url = "https://youtube.com/video123"
        self.client = Client(proxy_username="mock_user", proxy_password="mock_pass")

    @patch("yt_summarizer.youtube.YouTubeTranscriptApi.fetch")
    def test_get_transcript(self, mock_fetch):
        """Test that get_video_transcript returns the transcript text."""
        mock_fetch.return_value = [{"text": "Sample text", "start": 0, "duration": 5}]
        transcript = self.client.get_video_transcript(
            "https://youtube.com/watch?v=mock_id"
        )
        self.assertEqual(transcript, "Sample text")

    @patch("yt_summarizer.youtube.YouTubeTranscriptApi.fetch")
    def test_get_transcript_logs_outcome_without_transcript_content(self, mock_fetch):
        """Transcript diagnostics report progress without dumping transcript text."""
        mock_fetch.return_value = [{"text": "Sample text", "start": 0, "duration": 5}]

        with self.assertLogs("yt_summarizer.youtube", level=logging.DEBUG) as captured:
            transcript = self.client.get_video_transcript(
                "https://youtube.com/watch?v=mock_id"
            )

        self.assertEqual("Sample text", transcript)
        messages = "\n".join(captured.output)
        self.assertIn("Transcript fetch completed for video ID mock_id", messages)
        self.assertIn("1 snippets, 11 characters", messages)
        self.assertNotIn("Sample text", messages)

    @patch("yt_summarizer.youtube.YouTubeTranscriptApi.fetch")
    def test_get_transcript_from_snippet_iterator(self, mock_fetch):
        """Test that fetched transcript snippets are processed in a single pass."""
        mock_fetch.return_value = SimpleNamespace(
            snippets=iter(
                (
                    SimpleNamespace(text="Sample"),
                    SimpleNamespace(text="text"),
                )
            )
        )

        transcript = self.client.get_video_transcript(
            "https://youtube.com/watch?v=mock_id"
        )

        self.assertEqual(transcript, "Sample text")

    @patch("yt_summarizer.youtube.YouTubeTranscriptApi.fetch")
    def test_get_transcript_from_invalid_snippet_iterator_raises(self, mock_fetch):
        """Test that invalid fetched transcript snippets raise a TypeError."""
        mock_fetch.return_value = SimpleNamespace(
            snippets=iter((SimpleNamespace(duration=5),))
        )

        with self.assertRaisesRegex(TypeError, "Unsupported snippet type encountered."):
            self.client.get_video_transcript("https://youtube.com/watch?v=mock_id")

    def disable_oembed(self):
        """Disable the oEmbed shortcut so page-based tests hit the page."""
        patcher = patch.object(Client, "_get_oembed_title", return_value=None)
        patcher.start()
        self.addCleanup(patcher.stop)

    @patch("yt_summarizer.youtube.requests.get")
    def test_get_video_title_reads_open_graph_metadata(self, mock_get):
        """The page's Open Graph title should be returned."""
        self.disable_oembed()
        response = mock_get.return_value
        response.text = '<meta property="og:title" content="Example video">'

        title = self.client.get_video_title(self.mock_url)

        self.assertEqual("Example video", title)
        response.raise_for_status.assert_called_once_with()
        mock_get.assert_called_once_with(
            self.mock_url,
            proxies=self.client.proxy_config.to_requests_dict(),
            timeout=30,
        )

    @patch("yt_summarizer.youtube.requests.get")
    def test_get_video_title_uses_direct_request_without_proxy(self, mock_get):
        """Clients without proxy credentials request the video page directly."""
        self.disable_oembed()
        response = mock_get.return_value
        response.text = '<meta property="og:title" content="Direct video">'
        client = Client()

        title = client.get_video_title(self.mock_url)

        self.assertEqual("Direct video", title)
        mock_get.assert_called_once_with(self.mock_url, timeout=30)

    @patch("yt_summarizer.youtube.requests.get")
    def test_get_video_title_returns_fallback_when_metadata_is_missing(self, mock_get):
        """Missing title metadata should return the documented fallback."""
        self.disable_oembed()
        mock_get.return_value.text = "<html><title>Other title</title></html>"

        self.assertEqual("Title not found", self.client.get_video_title(self.mock_url))

    @patch("yt_summarizer.youtube.requests.get")
    def test_get_video_title_returns_fallback_on_request_error(self, mock_get):
        """Request failures should return the documented title fallback."""
        self.disable_oembed()
        mock_get.side_effect = requests.exceptions.RequestException("offline")

        self.assertEqual("Title not found", self.client.get_video_title(self.mock_url))

    @patch("yt_summarizer.youtube.requests.Session.get")
    def test_get_video_title_prefers_oembed(self, mock_get):
        """oEmbed supplies the title, through the proxy, without the watch page."""
        mock_get.return_value.json.return_value = {"title": " Short title "}

        self.assertEqual("Short title", self.client.get_video_title(self.mock_url))
        mock_get.assert_called_once()
        self.assertEqual(
            mock_get.call_args.kwargs["proxies"],
            self.client.proxy_config.to_requests_dict(),
        )

    @patch("yt_summarizer.youtube.requests.get")
    @patch(
        "yt_summarizer.youtube.requests.Session.get",
        side_effect=requests.exceptions.RequestException("x"),
    )
    def test_get_video_title_falls_back_to_page_when_oembed_fails(
        self, _mock_session_get, mock_get
    ):
        """A failed oEmbed call falls back to the Open Graph page title."""
        page = SimpleNamespace(
            text='<meta property="og:title" content="Page title">',
            raise_for_status=lambda: None,
        )
        mock_get.return_value = page

        self.assertEqual("Page title", self.client.get_video_title(self.mock_url))


if __name__ == "__main__":
    unittest.main()


def test_transcript_languages_put_requested_language_first():
    """The requested language leads and fallbacks are not duplicated."""
    languages = transcript_languages("es")
    assert languages[0] == "es"
    assert len(languages) == len(set(languages))
    assert transcript_languages("en")[0] == "en"


NEXT_BODY = (
    '{"videoPrimaryInfoRenderer":{}}'
    '{"originalViewCount":"1844461837"}'
    '"expandedLikeCountIfIndifferent":{"content":"19,531,063"}'
)


def test_parse_next_stats():
    """Exact views and likes are parsed; subscribers are not tracked."""
    assert parse_next_stats(NEXT_BODY) == {
        "view_count": 1844461837,
        "like_count": 19531063,
    }


@patch("yt_summarizer.youtube.requests.Session.post")
def test_get_video_stats_uses_proxy_and_skips_ytdlp(mock_post):
    """The proxy is used and yt-dlp is not called when counts are found."""
    mock_post.return_value = SimpleNamespace(
        text=NEXT_BODY, raise_for_status=lambda: None
    )
    client = Client(proxy_username="u", proxy_password="p")
    with patch("yt_summarizer.youtube.yt_dlp.YoutubeDL") as mock_ytdl:
        stats = client.get_video_stats("https://www.youtube.com/watch?v=abc")
    assert stats["view_count"] == 1844461837
    assert (
        mock_post.call_args.kwargs["proxies"] == client.proxy_config.to_requests_dict()
    )
    mock_ytdl.assert_not_called()


@patch("yt_summarizer.youtube.requests.Session.post")
def test_get_video_stats_views_only_uses_proxy_and_ignores_likes(mock_post):
    """Metrics-only requests use the configured proxy without video extraction."""
    mock_post.return_value = SimpleNamespace(
        text=NEXT_BODY, raise_for_status=lambda: None
    )
    client = Client(proxy_username="u", proxy_password="p")
    url = "https://www.youtube.com/watch?v=abc"
    with patch("yt_summarizer.youtube.yt_dlp.YoutubeDL") as mock_ytdl:
        assert client.get_video_stats(url, views_only=True) == {
            "view_count": 1844461837
        }
    mock_post.assert_called_once()
    assert mock_post.call_args.kwargs["json"]["videoId"] == "abc"
    assert (
        mock_post.call_args.kwargs["proxies"] == client.proxy_config.to_requests_dict()
    )
    mock_ytdl.assert_not_called()


@pytest.mark.parametrize(
    "response",
    [
        requests.ConnectionError("offline"),
        requests.exceptions.RetryError("429"),
        '{"contents":{}}',
        '{"videoPrimaryInfoRenderer":{}}',
        '{"videoPrimaryInfoRenderer":{},"expandedLikeCountIfIndifferent":{"content":"5"}}',
    ],
)
@patch("yt_summarizer.youtube.requests.Session.post")
def test_get_video_stats_views_only_never_falls_back(mock_post, response):
    """Failed or missing view counts must not trigger yt-dlp."""
    if isinstance(response, requests.RequestException):
        mock_post.side_effect = response
    else:
        mock_post.return_value = SimpleNamespace(
            text=response, raise_for_status=lambda: None
        )
    with patch("yt_summarizer.youtube.yt_dlp.YoutubeDL") as mock_ytdl:
        assert (
            Client().get_video_stats(
                "https://www.youtube.com/watch?v=abc", views_only=True
            )
            == {}
        )
    mock_ytdl.assert_not_called()


@patch("yt_summarizer.youtube.requests.Session.post")
def test_get_video_stats_falls_back_to_ytdlp(mock_post):
    """yt-dlp is used when the API request fails."""
    mock_post.side_effect = requests.ConnectionError()
    with patch("yt_summarizer.youtube.yt_dlp.YoutubeDL") as mock_ytdl:
        mock_ytdl.return_value.__enter__.return_value.extract_info.return_value = {
            "view_count": 7
        }
        stats = Client().get_video_stats("https://www.youtube.com/watch?v=abc")
    assert stats == {"view_count": 7}


@patch("yt_summarizer.youtube.requests.Session.post")
def test_get_video_stats_skips_ytdlp_when_rate_limited(mock_post):
    """Persistent rate limiting must not escalate to the heavy page scrape."""
    mock_post.side_effect = requests.exceptions.RetryError("429")
    with patch("yt_summarizer.youtube.yt_dlp.YoutubeDL") as mock_ytdl:
        stats = Client().get_video_stats("https://www.youtube.com/watch?v=abc")
    assert stats == {}
    mock_ytdl.assert_not_called()


def test_session_retries_rate_limited_requests():
    """The shared session backs off on 429 and honors Retry-After."""
    retry = Client().session.get_adapter("https://www.youtube.com").max_retries
    assert 429 in retry.status_forcelist
    assert retry.respect_retry_after_header
    assert retry.allowed_methods is None


@pytest.mark.parametrize("status", [302, 429, 503])
def test_metrics_makes_one_attempt_without_redirects_or_retries(monkeypatch, status):
    """Real HTTP errors and redirects cannot multiply metrics requests."""
    attempts = []

    class Handler(BaseHTTPRequestHandler):
        """HTTP handler used to simulate redirects and retryable responses."""

        def do_POST(self):  # pylint: disable=invalid-name
            """Record each attempt and return a redirect or retryable status."""
            attempts.append(self.path)
            self.rfile.read(int(self.headers["Content-Length"]))
            self.send_response(status)
            self.send_header("Location", "/redirect")
            self.send_header("Content-Length", "0")
            self.end_headers()

        def do_GET(self):  # pylint: disable=invalid-name
            """Record a followed redirect so the attempt assertion catches it."""
            attempts.append(self.path)
            self.send_response(200)
            self.send_header("Content-Length", "0")
            self.end_headers()

        def log_message(self, *_args):
            """Suppress the test HTTP server's access log."""

    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
        thread = threading.Thread(target=server.serve_forever)
        thread.start()
        client = Client()
        adapter = client.metrics_session.get_adapter("https://www.youtube.com")
        client.metrics_session.mount("http://", adapter)
        client.metrics_session.trust_env = False
        monkeypatch.setattr(
            "yt_summarizer.youtube.NEXT_ENDPOINT",
            f"http://127.0.0.1:{server.server_port}/next",
        )
        try:
            assert (
                client.get_video_stats(
                    "https://www.youtube.com/watch?v=abc", views_only=True
                )
                == {}
            )
            assert attempts == ["/next"]
        finally:
            client.metrics_session.close()
            client.session.close()
            server.shutdown()
            thread.join()


@patch("yt_summarizer.youtube.requests.Session.post")
def test_get_video_stats_skips_ytdlp_for_unavailable_video(mock_post):
    """Private or deleted videos must not trigger the heavy page scrape."""
    mock_post.return_value = SimpleNamespace(
        text='{"contents":{"twoColumnWatchNextResults":{}}}',
        raise_for_status=lambda: None,
    )
    with patch("yt_summarizer.youtube.yt_dlp.YoutubeDL") as mock_ytdl:
        stats = Client().get_video_stats("https://www.youtube.com/watch?v=abc")
    assert stats == {}
    mock_ytdl.assert_not_called()


@patch("yt_summarizer.youtube.requests.Session.post")
def test_get_video_stats_falls_back_when_counts_move(mock_post):
    """An available video without parseable counts still uses yt-dlp."""
    mock_post.return_value = SimpleNamespace(
        text='{"videoPrimaryInfoRenderer":{}}', raise_for_status=lambda: None
    )
    with patch("yt_summarizer.youtube.yt_dlp.YoutubeDL") as mock_ytdl:
        mock_ytdl.return_value.__enter__.return_value.extract_info.return_value = {
            "view_count": 3
        }
        stats = Client().get_video_stats("https://www.youtube.com/watch?v=abc")
    assert stats == {"view_count": 3}
