# Update YouTube metrics for summarized videos

Use this guide to refresh the public YouTube view counts of videos you already
summarized, without regenerating any summary.

## Before you begin

- You have a local OKF bundle that contains video notes,
  such as the `docs/` directory of `yt-conferences`.
- You have network access to YouTube.
  Configure `PROXY_USERNAME` and `PROXY_PASSWORD`, or pass `--proxy-username`
  and `--proxy-password`, to route requests through the Webshare proxy.
- You don't need an LLM, a transcript, or Notion credentials.

## Refresh the metrics

Run the command with `--update-metrics` and point `--output-dir` at the bundle
root:

```bash
yt_summarizer --update-metrics --output-dir ../yt-conferences/docs
```

The command visits every `<root>/<playlist>/<video-id>.md` note and prints a
result like this:

```text
Updating YouTube metrics of stored videos...
Updated 120 video(s); 3 failed.
```

All playlists (conferences) under the root are processed in one run.
View counts are fetched in parallel (up to eight workers), without downloading
transcripts, subtitles, media manifests, or the full watch page.
Views come from a small YouTube response (about 70 KB per video) requested
through the proxy when configured, with no YouTube API key.
The command never falls back to yt-dlp or full video extraction.
Each video gets at most one HTTP attempt, with no automatic retries or redirects.

### Limit proxy usage

By default, every run refreshes all stored video notes. To cap the number of
requests for one run:

```bash
yt_summarizer --update-metrics --output-dir ../yt-conferences/docs --metrics-max-requests 100
```

Failures count toward the cap. Notes beyond the cap are reported as skipped and
left untouched; subsequent runs start from the beginning, not where this run stopped.

A 1 GB/month Webshare allowance is a bandwidth limit, not a request allowance.
For illustration, at 70 KB per response, 1,000 videos would transfer roughly
70 MB before request and connection overhead. Actual response sizes and proxy
billing can differ. This is not a measured usage guarantee.
The cap applies to this run only: it does not track monthly usage or traffic
from other applications. Check your remaining Webshare bandwidth before large
or repeated refreshes.

## Check the result

Open any video note.
Its `youtube_stats.view_count` frontmatter now holds the current view count.
Existing likes are preserved:

```yaml
youtube_stats:
  view_count: 2152
  like_count: 75
```

Review the changes with `git diff`.
Only `youtube_stats.view_count` should differ.

## Handle failures

A video counts as failed when YouTube returns no view count for it,
for example because it is private or was deleted.
The command leaves the note untouched and keeps its last known values.
Rerun the command later,
or run with `--log-level DEBUG` and check `yt_summarizer.log` for the cause.

A response containing likes but no views also counts as failed.
A zero view count does not replace a previously positive count.

## Related

- [CLI and configuration reference](../references/index.md#filesystem-contract)
- [Run the application](running-application.md)
