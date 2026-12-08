# Copyright (c) 2026
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#    http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
# implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Data model for YouTube video information.

Defines the YouTubeVideo class which represents a YouTube video with all its
metadata including transcript, summaries, and extracted key points. This class
serves as the core data structure for the application.
"""

import hashlib
import logging
from collections.abc import Mapping

logger = logging.getLogger(__name__)

YOUTUBE_STAT_FIELDS = {
    "view_count": "view_count",
    "like_count": "like_count",
}


def normalize_youtube_stats(data: object) -> dict[str, int]:
    """Keep only recognized, non-negative counts, including zero.

    ``bool`` is excluded because it is a subclass of ``int``.
    """
    if not isinstance(data, Mapping):
        return {}

    return {
        key: value
        for key in YOUTUBE_STAT_FIELDS
        if isinstance(value := data.get(key), int)
        and not isinstance(value, bool)
        and value >= 0
    }


def merge_youtube_stats(
    current: Mapping[str, int] | None, fresh: Mapping[str, int]
) -> dict[str, int]:
    """Overlay ``fresh`` counts on ``current`` without losing known values.

    Counts missing from ``fresh`` are kept. A fresh view count of zero never
    replaces a positive one: YouTube serves zero for degraded responses (consent
    or rate-limit pages), and real view counts don't drop to zero.
    """
    merged = dict(current or {})
    for key, value in fresh.items():
        if key == "view_count" and value == 0 and merged.get(key, 0) > 0:
            continue
        merged[key] = value
    return merged


class YouTubeVideo:
    """Represents a YouTube video with its metadata and analysis results.

    Attributes:
        id: Unique identifier for the video in the Notion database.
        url: The YouTube video URL.
        title: The video title extracted from YouTube.
        transcript: The complete video transcript.
        summary: LLM-generated summary of the video content.
        main_points: LLM-extracted key points and takeaways from the video.
        youtube_stats: Public YouTube counts stored only in OKF.

    Example:
        >>> video = YouTubeVideo(
        ...     url="https://www.youtube.com/watch?v=demo",
        ...     title="Demo",
        ...     summary="Concise summary.",
        ... )
        >>> str(video).splitlines() == [
        ...     "URL: https://www.youtube.com/watch?v=demo",
        ...     "Title: Demo",
        ...     "Transcript: ",
        ...     "Summary: Concise summary.",
        ...     "Main Points: ",
        ... ]
        True
    """

    # pylint: disable=redefined-builtin,too-many-arguments,too-many-positional-arguments
    def __init__(
        self,
        url: str,
        id: str | None = None,
        title: str = "",
        transcript: str = "",
        summary: str = "",
        main_points: str = "",
        *,
        youtube_stats: Mapping[str, object] | None = None,
    ):
        """Initialize a YouTubeVideo instance.

        Args:
            id: Unique identifier for the video in the database.
            url: Full YouTube video URL.
            title: Video title (optional, can be filled later).
            transcript: Video transcript text (optional, can be filled later).
            summary: Generated summary (optional, can be filled later).
            main_points: Extracted key points (optional, can be filled later).
            youtube_stats: Previously observed public YouTube counts.
        """
        self.id = id
        self.url = url
        self.title = title
        self.transcript = transcript
        self.summary = summary
        self.main_points = main_points
        self.youtube_stats = normalize_youtube_stats(youtube_stats)

    def __repr__(self):
        """Return a detailed representation of the YouTubeVideo object.

        Shows content lengths for debugging and logging purposes.
        """
        return (
            f"YouTubeVideo(url={self.url}, title={self.title}, "
            f"transcript_length={len(self.transcript) if self.transcript else 0}, "
            f"summary_length={len(self.summary) if self.summary else 0}, "
            f"main_points_length={len(self.main_points) if self.main_points else 0})"
        )

    def __str__(self):
        """Return a human-readable string representation of the video data.

        Displays all video information in a formatted multi-line output.
        """
        return (
            f"URL: {self.url}\nTitle: {self.title}\n"
            f"Transcript: {self.transcript}\nSummary: {self.summary}\n"
            f"Main Points: {self.main_points}"
        )

    def __eq__(self, other: object) -> bool:
        """Compare two YouTubeVideo instances for value equality."""
        if not isinstance(other, YouTubeVideo):
            return NotImplemented
        return (
            self.id == other.id
            and self.url == other.url
            and self.title == other.title
            and self.transcript == other.transcript
            and self.summary == other.summary
            and self.main_points == other.main_points
            and self.youtube_stats == other.youtube_stats
        )

    def compute_hash(self):
        """Compute a content hash for change detection.

        The hash covers only the presentation fields persisted in Notion.

        Examples:
            >>> first = YouTubeVideo(
            ...     url="https://www.youtube.com/watch?v=demo",
            ...     title="Demo",
            ...     transcript="first transcript",
            ...     summary="Summary",
            ...     main_points="- point",
            ... )
            >>> second = YouTubeVideo(
            ...     url="https://www.youtube.com/watch?v=demo",
            ...     title="Demo",
            ...     transcript="updated transcript",
            ...     summary="Summary",
            ...     main_points="- point",
            ... )
            >>> first.compute_hash() == second.compute_hash()
            True
        """
        data = f"{self.title}{self.url}{self.summary}{self.main_points}"
        return hashlib.sha256(data.encode()).hexdigest()
