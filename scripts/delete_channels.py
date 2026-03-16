#!/usr/bin/env python3
"""
Bulk-delete all posts from one or more Mattermost channels.

Uses the Mattermost REST API v4.
Always fetches page 0 so that shifted posts are not skipped after deletions.

Usage:
    1. Set SERVER, TOKEN, HOST, and CHANNELS below (or via environment variables).
    2. pip3 install requests
    3. python3 delete_channels.py
"""

import os
import requests

# ── Configuration ────────────────────────────────────────────────────────────
# Mattermost server URL (include scheme and port)
SERVER = os.environ.get("MM_SERVER", "https://localhost:443")

# Personal-access or bot token with permission to delete posts
TOKEN = os.environ.get("MM_TOKEN", "your-mattermost-token")

# Host header sent with every request (useful when connecting via IP / tunnel)
HOST = os.environ.get("MM_HOST", "chat.example.com")

# Channel IDs whose posts should be purged
CHANNELS = [
    # "paste-channel-id-here",
]

# How many posts to fetch per API call (max 200 per Mattermost docs, but 60 is safe)
PER_PAGE = 200
# ─────────────────────────────────────────────────────────────────────────────

HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Host": HOST,
}


def get_posts(channel_id: str, page: int = 0) -> dict:
    """Fetch a page of posts from a channel. Returns a dict of {post_id: post}."""
    url = f"{SERVER}/api/v4/channels/{channel_id}/posts"
    params = {"page": page, "per_page": PER_PAGE}
    response = requests.get(url, headers=HEADERS, params=params, verify=False)
    response.raise_for_status()
    return response.json().get("posts", {})


def delete_post(post_id: str) -> None:
    """Delete a single post by its ID."""
    url = f"{SERVER}/api/v4/posts/{post_id}"
    response = requests.delete(url, headers=HEADERS, verify=False)
    response.raise_for_status()


def purge_channel(channel_id: str) -> int:
    """Delete every post in a channel. Returns the number of deleted posts."""
    deleted = 0
    while True:
        posts = get_posts(channel_id, page=0)
        if not posts:
            break
        for post_id in posts:
            try:
                delete_post(post_id)
                deleted += 1
                print(f"  Deleted: {post_id}")
            except requests.HTTPError as e:
                print(f"  Failed:  {post_id} — {e}")
    return deleted


if __name__ == "__main__":
    if not CHANNELS:
        print("No channel IDs configured. Add them to the CHANNELS list or set them via env.")
        raise SystemExit(1)

    for channel_id in CHANNELS:
        print(f"\n{'='*60}")
        print(f"Purging channel: {channel_id}")
        print(f"{'='*60}")
        total = purge_channel(channel_id)
        print(f"Done — {total} post(s) deleted from {channel_id}")
