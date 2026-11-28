#!/usr/bin/env python3
"""Diff manifest.json between two commits and draft a Buttondown email for
any newly-added photos. Runs inside the notify-subscribers GitHub Action.

Stdlib only -- no pip install step, matching this project's no-build-step
static site.
"""
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request

ZERO_SHA = "0" * 40

# TODO(Dwight): set this to the site's real GitHub Pages URL once confirmed
# in repo Settings -> Pages. Don't guess it.
SITE_BASE_URL = "https://REPLACE_WITH_SITE_URL"

# Safety default: always create a draft for manual review. Once you trust
# the pipeline, flip this to True -- but note that actually auto-sending
# also requires setting status to "about_to_send" below AND adding the
# "X-Buttondown-Live-Dangerously: true" header to the request, per
# Buttondown's API.
AUTO_SEND = False


def load_manifest_at(sha):
    if sha in (None, "", ZERO_SHA):
        return []
    result = subprocess.run(
        ["git", "show", f"{sha}:manifest.json"],
        capture_output=True, text=True,
    )
    if result.returncode != 0:
        # File didn't exist at that commit yet.
        return []
    return json.loads(result.stdout)


def build_email(new_entries):
    lines = ["New astrophotos have been added to Sky Viewer:", ""]
    for entry in new_entries:
        lines.append(f"- {entry.get('name', entry.get('id'))} ({entry.get('category', 'uncategorized')})")
    lines.append("")
    lines.append(f"See them here: {SITE_BASE_URL}")
    subject = f"Sky Viewer: {len(new_entries)} new photo{'s' if len(new_entries) != 1 else ''} added"
    body = "\n".join(lines)
    return subject, body


def send_draft(subject, body, api_key):
    payload = {"subject": subject, "body": body, "status": "about_to_send" if AUTO_SEND else "draft"}
    data = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        "https://api.buttondown.com/v1/emails",
        data=data,
        method="POST",
        headers={
            "Authorization": f"Token {api_key}",
            "Content-Type": "application/json",
        },
    )
    if AUTO_SEND:
        request.add_header("X-Buttondown-Live-Dangerously", "true")
    try:
        with urllib.request.urlopen(request) as response:
            print(f"Buttondown responded {response.status}")
    except urllib.error.HTTPError as error:
        print(f"Buttondown request failed ({error.code}): {error.read().decode('utf-8', 'replace')}")
        sys.exit(1)


def main():
    before_sha = os.environ.get("BEFORE_SHA", "")
    after_sha = os.environ.get("AFTER_SHA", "")
    dry_run = os.environ.get("DRY_RUN", "false").lower() == "true"
    api_key = os.environ.get("BUTTONDOWN_API_KEY", "")

    if before_sha in ("", ZERO_SHA):
        print("Initial push (no previous manifest state) -- skipping notification.")
        return

    old_manifest = load_manifest_at(before_sha)
    new_manifest = load_manifest_at(after_sha)

    old_ids = {entry["id"] for entry in old_manifest}
    new_entries = [entry for entry in new_manifest if entry["id"] not in old_ids]

    if not new_entries:
        print("manifest.json changed but no new entries were added -- skipping notification.")
        return

    subject, body = build_email(new_entries)

    if dry_run:
        print("DRY RUN -- would send:")
        print(f"Subject: {subject}")
        print(body)
        return

    if not api_key:
        print("BUTTONDOWN_API_KEY is not set.")
        sys.exit(1)

    send_draft(subject, body, api_key)


if __name__ == "__main__":
    main()
