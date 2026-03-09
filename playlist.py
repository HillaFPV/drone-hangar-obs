import argparse
import json
import random
from typing import Any, cast

from yt_dlp import YoutubeDL


def seconds_to_mm_ss(seconds):
    m, s = divmod(seconds, 60)
    if m == 0:
        return f"{s:02d}s"
    else:
        return f"{m}:{s:02d}"


# Simple list of emojis to choose from.
emojis = [
    "🚁",
    "💨",
    "⚡",
    "🎥",
    "🎬",
    "💥",
    "🚀",
    "🔥",
    "🤩",
    "✈️",
    "👀",
    "🌪️",
    "🎙️",
    "📺",
    "📻",
    "▶️",
    "🎤",
    "🎧",
]


def main():
    """Main function to process the YouTube playlist and print channel info."""
    parser = argparse.ArgumentParser(description="Process a YouTube playlist URL.")
    parser.add_argument("playlist_url", nargs="?", help="YouTube playlist URL")
    parser.add_argument(
        "--url", dest="playlist_url_option", help="YouTube playlist URL"
    )
    parser.add_argument(
        "--debug",
        action="store_true",
        help="Dump full payloads for each playlist item",
    )
    args = parser.parse_args()

    playlist_url = (args.playlist_url_option or args.playlist_url or "").strip()
    if not playlist_url:
        playlist_url = input("Drop the youtube playlist URL: ").strip()

    if not playlist_url:
        print("No playlist URL provided.")
        return

    print("Fetching video list from the playlist. This will take a moment...")

    try:
        ydl_opts: Any = {
            "ignoreerrors": True,
            "quiet": True,
            "no_warnings": not args.debug,
            "download": False,
        }

        with YoutubeDL(ydl_opts) as ydl:
            playlist_data = cast(
                dict[str, Any], ydl.extract_info(playlist_url, download=False)
            )

        # Iterate through valid entries (individual videos)
        valid_entries = [video for video in playlist_data.get("entries", []) if video]
        total_videos = len(valid_entries)

        if total_videos == 0:
            print("No playable videos found in playlist.")
            return

        for vid_num, video in enumerate(valid_entries, start=1):
            if args.debug:
                print(f"--- DEBUG payload for item {vid_num} ---")
                print(json.dumps(video, indent=2, ensure_ascii=False, default=str))

            percent_complete = (vid_num / total_videos) * 100
            print(f"[{vid_num}/{total_videos} - {percent_complete:.1f}%]")
            print(
                f"{video.get('title')} ({seconds_to_mm_ss(video.get('duration'))}) | "
            )
            print(f"{video.get('webpage_url')} | ")
            # print(f"Views: {video.get('view_count')} / Thumbs Up: {video.get('like_count')} | ")
            print(
                f"{video.get('uploader')} ({video.get('channel_follower_count')} subs - {video.get('uploader_url')}?sub_confirmation=1)"
            )
            print()

            if vid_num == 3:
                print(f"\n>>> ANXIETY SIMULATOR v4.20 patch level 69 <<<\n")

            video_url = video.get("url")
            if not video_url:
                continue

    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
