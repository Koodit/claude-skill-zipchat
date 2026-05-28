#!/usr/bin/env python3
"""
Fetch Zipchat conversations and their messages for a given date range.

Usage:
    python fetch_conversations.py <api_key> <chat_id> <start_iso> <end_iso>

Output:
    JSON array of conversations (with messages) written to stdout.
    Progress messages written to stderr.

Requirements:
    Python 3.6+ standard library only (no external dependencies).
"""
import urllib.request
import urllib.parse
import json
import sys
from datetime import datetime

BASE_URL = "https://app.zipchat.ai/api/integrations/backend_api/v1"

# Cloudflare sits in front of the Zipchat API and blocks Python's default
# User-Agent. A browser-like UA is required for requests to succeed.
USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/120.0.0.0 Safari/537.36"
)


def build_headers(api_key):
    return {
        "Authorization": f"Bearer {api_key}",
        "User-Agent": USER_AGENT,
        "Accept": "application/json",
    }


def api_get(path, headers, params=None):
    url = f"{BASE_URL}{path}"
    if params:
        url += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        print(f"HTTP {e.code} — {url}\n{body}", file=sys.stderr)
        return None


def fetch_all_conversations(headers, chat_id, start_date, end_date):
    """Paginate through conversations filtered by start_date, trim to end_date."""
    conversations = []
    page = 1
    end_dt = datetime.fromisoformat(end_date.replace("Z", "+00:00"))

    while True:
        data = api_get(f"/chats/{chat_id}/conversations", headers, {
            "page": page,
            "per_page": 100,
            "last_message_at_since": start_date,
        })
        if not data:
            break

        items = data.get("conversations", [])
        if not items:
            break

        for conv in items:
            last_msg_at = conv.get("last_message_at") or conv.get("updated_at") or ""
            if last_msg_at:
                try:
                    conv_dt = datetime.fromisoformat(last_msg_at.replace("Z", "+00:00"))
                    if conv_dt > end_dt:
                        continue
                except Exception:
                    pass
            conversations.append(conv)

        pag = data.get("pagination", {})
        if page >= pag.get("total_pages", 1):
            break
        page += 1

    return conversations


def fetch_messages(headers, chat_id, conv_id):
    """Fetch all message pages for a single conversation."""
    messages = []
    page = 1

    while True:
        data = api_get(f"/chats/{chat_id}/conversations/{conv_id}", headers, {
            "message_page": page,
            "message_per_page": 200,
        })
        if not data:
            break

        conv_data = data.get("conversation", data)
        msgs = conv_data.get("messages", [])
        messages.extend(msgs)

        msg_meta = conv_data.get("messages_meta", conv_data.get("messages_pagination", {}))
        if page >= msg_meta.get("total_pages", 1):
            break
        page += 1

    return messages


def main():
    if len(sys.argv) < 5:
        print(
            "Usage: fetch_conversations.py <api_key> <chat_id> <start_iso> <end_iso>",
            file=sys.stderr,
        )
        sys.exit(1)

    api_key, chat_id, start_date, end_date = (
        sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
    )
    headers = build_headers(api_key)

    print(f"Fetching conversations {start_date} → {end_date} (chat {chat_id})...", file=sys.stderr)
    conversations = fetch_all_conversations(headers, chat_id, start_date, end_date)
    print(f"Found {len(conversations)} conversations. Fetching messages...", file=sys.stderr)

    results = []
    for i, conv in enumerate(conversations):
        conv_id = conv.get("id")
        print(f"  [{i + 1}/{len(conversations)}] conv {conv_id}", file=sys.stderr)
        messages = fetch_messages(headers, chat_id, conv_id)

        text_messages = [
            {
                "role": m.get("role", "unknown"),
                "content": m.get("message", m.get("content", m.get("body", ""))),
                "created_at": m.get("created_at", ""),
                "manual_reply": m.get("manual_reply", False),
            }
            for m in messages
            if m.get("message") or m.get("content") or m.get("body")
        ]

        results.append({
            "id": conv_id,
            "created_at": conv.get("created_at", ""),
            "last_message_at": conv.get("last_message_at", ""),
            "channel": conv.get("channel", ""),
            "lead": conv.get("lead"),
            "escalated": conv.get("last_escalated_at") is not None,
            "manual_reply_mode": conv.get("manual_reply_mode", False),
            "messages": text_messages,
            "message_count": len(text_messages),
        })

    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
