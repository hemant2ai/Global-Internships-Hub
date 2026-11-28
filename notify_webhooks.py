"""Zero-dependency Discord / Telegram broadcaster for open global internships."""

from __future__ import annotations

import argparse
import json
import os
import urllib.request
from pathlib import Path
from typing import Any

JSON_PATH = Path(__file__).resolve().parent / "data" / "global_internships.json"


def build_digest_message(payload: dict[str, Any], *, max_items: int = 8) -> str:
    opps = payload.get("opportunities", [])
    featured = [o for o in opps if o.get("Status") in ("Open Now", "Rolling")][:max_items]
    lines = [
        f"Global Internships Hub ({payload.get('as_of_date', '')}) — {payload.get('total', 0)} Total | {payload.get('fully_funded_count', 0)} Fully Funded",
        "",
    ]
    for o in featured:
        lines.append(
            f"• [{o['Category']} | {o['Region']}] {o['Organization']} — {o['Program/Role']} ({o['Funding/Stipend']}) -> {o['Application Link']}"
        )
    return "\n".join(lines)


def send_webhook(url: str, payload: dict[str, Any]) -> None:
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "User-Agent": "Global-Internships-Notifier/1.0"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=10):
        pass


def main() -> None:
    parser = argparse.ArgumentParser(description="Broadcast open international internships.")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--max-items", type=int, default=8)
    args = parser.parse_args()

    data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    msg = build_digest_message(data, max_items=args.max_items)
    if args.dry_run:
        print(msg)
        return

    sent = False
    d_url = os.environ.get("DISCORD_WEBHOOK_URL", "").strip()
    if d_url:
        send_webhook(d_url, {"content": msg[:1950]})
        sent = True
    tg_tok, tg_chat = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip(), os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    if tg_tok and tg_chat:
        send_webhook(f"https://api.telegram.org/bot{tg_tok}/sendMessage", {"chat_id": tg_chat, "text": msg[:4000]})
        sent = True
    if not sent:
        print("No DISCORD_WEBHOOK_URL or TELEGRAM_BOT_TOKEN/TELEGRAM_CHAT_ID set.")


if __name__ == "__main__":
    main()
