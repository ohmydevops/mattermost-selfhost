#!/usr/bin/env python3
"""Bulk-delete all posts from specified Mattermost channels via the REST API."""

import os
import sys

import requests
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

SERVER = os.environ.get("MM_SERVER", "https://localhost:443")
TOKEN = os.environ.get("MM_TOKEN", "")

CHANNELS = [
    # Add channel IDs here
]

PER_PAGE = 500

if not TOKEN:
    print("Error: MM_TOKEN environment variable is required.")
    sys.exit(1)

HEADERS = {"Authorization": f"Bearer {TOKEN}"}

def get_posts(channel_id, page=0):
    url = f"{SERVER}/api/v4/channels/{channel_id}/posts"
    params = {"page": page, "per_page": PER_PAGE}
    response = requests.get(url, headers=HEADERS, params=params, verify=False)
    response.raise_for_status()
    return response.json().get("posts", {})

def delete_post(post_id):
    url = f"{SERVER}/api/v4/posts/{post_id}"
    response = requests.delete(url, headers=HEADERS, verify=False)
    response.raise_for_status()

for channel_id in CHANNELS:
    print(f"\n{'='*50}")
    print(f"Channel: {channel_id}")
    deleted = 0
    failed = set()
    while True:
        posts = get_posts(channel_id, page=0)
        to_delete = [pid for pid in posts if pid not in failed]
        if not to_delete:
            break
        for post_id in to_delete:
            try:
                delete_post(post_id)
                deleted += 1
                print(f"  ✓ Deleted {post_id} ({deleted} total)")
            except requests.HTTPError as e:
                failed.add(post_id)
                print(f"  ✗ Skipped {post_id} ({e.response.status_code})")
    print(f"Done — {deleted} deleted, {len(failed)} skipped")
