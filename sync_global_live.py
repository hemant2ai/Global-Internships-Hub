"""Fetch live international internships across Greenhouse, Lever, Ashby, SmartRecruiters & Remotive."""

from __future__ import annotations

import json
import re
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

INTERN_TITLE_RE = re.compile(
    r"\b(intern|internship|internships|co-op|apprentice|fellow|summer analyst|trainee)\b",
    re.IGNORECASE,
)
DEFAULT_TIMEOUT_SEC = 10
USER_AGENT = "Global-Internships-Hub-Bot/1.0 (+https://github.com/hemant2ai/Global-Internships-Hub)"


def _fetch_json(url: str, timeout: int = DEFAULT_TIMEOUT_SEC) -> Any:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def infer_region_mode_visa(location: str, *, remote_flag: bool = False, workplace_type: str = "") -> tuple[str, str, str, str]:
    """Return (region, clean_location, mode, visa_rule) for a public job listing."""
    loc = (location or "").strip()
    low = loc.lower()
    wp = workplace_type.strip().lower()

    if remote_flag or "remote" in low or wp == "remote" or any(t in low for t in ("anywhere", "worldwide", "distributed")):
        mode = "Remote"
    elif "hybrid" in low or wp == "hybrid":
        mode = "Hybrid"
    else:
        mode = "Onsite"

    if any(t in low for t in ("united kingdom", "london", ", uk", "gb")):
        region = "UK"
    elif any(
        t in low
        for t in (
            "germany", "berlin", "munich", "stuttgart", "switzerland", "zurich", "geneva", "meyrin",
            "france", "paris", "netherlands", "amsterdam", "dublin", "ireland", "europe", "emea",
            "stockholm", "poland", "spain", "belgium", "ch", "fr", "de",
        )
    ):
        region = "Europe"
    elif any(t in low for t in ("singapore", "japan", "tokyo", "india", "bengaluru", "hyderabad", "sydney", "australia", "seoul", "taipei", "apac")):
        region = "Asia-Pacific"
    elif any(t in low for t in ("united states", "usa", "san francisco", "new york", "seattle", "austin", "boston", "canada", "toronto", "vancouver", "waterloo", "montreal")) or re.search(r",\s*(ca|ny|tx|wa|ma|il|pa|co|va|on|bc|qc)\b", low):
        region = "North America"
    else:
        region = "Global / Remote" if mode == "Remote" else "North America"

    if mode == "Remote" and not any(t in low for t in ("us only", "united states only", "canada only")):
        visa_rule = "No Visa Needed (Remote)"
    elif any(t in low for t in ("us only", "united states only")):
        visa_rule = "US Work Authorization Required"
    else:
        visa_rule = "Check Regional Sponsorship / Campus Track"

    return region, (loc or "Global Remote"), mode, visa_rule


def _parse_iso_date(value: Any) -> str:
    if isinstance(value, (int, float)):
        ts = float(value) / 1000.0 if value > 1e11 else float(value)
        return datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%d")
    if isinstance(value, str) and value.strip():
        m = re.match(r"(\d{4}-\d{2}-\d{2})", value.strip())
        if m:
            return m.group(1)
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def _build_row(
    org: str,
    role: str,
    board: dict[str, Any],
    loc_raw: str,
    posted: str,
    url: str,
    source: str,
    *,
    remote_flag: bool = False,
    wp: str = "",
) -> dict[str, str]:
    region, clean_loc, mode, visa = infer_region_mode_visa(loc_raw, remote_flag=remote_flag, workplace_type=wp)
    if board.get("visa"):
        visa = str(board["visa"])
    return {
        "Organization": org,
        "Program/Role": role,
        "Category": board.get("category") or "Private Tech & Quant",
        "Domain": board.get("domain") or "Software & AI",
        "Region": region,
        "Location": clean_loc,
        "Mode": mode,
        "Visa/Citizenship Rule": visa,
        "Eligibility": board.get("eligibility") or "UG / Masters / PhD Students Globally",
        "Open Window": "Live Opening",
        "Deadline": "Rolling",
        "Funding/Stipend": board.get("funding") or "Paid (Company Standard)",
        "Perks": f"Live Global ATS Opening (Updated {posted})",
        "Application Link": url,
        "Status": "Rolling",
        "Source": source,
    }


def fetch_greenhouse_board(board: dict[str, Any], fetch_fn: Any = _fetch_json) -> list[dict[str, str]]:
    slug = board["slug"]
    org = board.get("organization") or slug.title()
    data = fetch_fn(f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs")
    out: list[dict[str, str]] = []
    for job in (data.get("jobs", []) if isinstance(data, dict) else []):
        title = str(job.get("title") or "").strip()
        url = str(job.get("absolute_url") or "").strip()
        if not title or not url.startswith(("http://", "https://")) or not INTERN_TITLE_RE.search(title):
            continue
        loc_raw = str((job.get("location") or {}).get("name") or "")
        posted = _parse_iso_date(job.get("updated_at") or job.get("first_published"))
        out.append(_build_row(org, title, board, loc_raw, posted, url, "Greenhouse"))
    return out


def fetch_lever_board(board: dict[str, Any], fetch_fn: Any = _fetch_json) -> list[dict[str, str]]:
    slug = board["slug"]
    org = board.get("organization") or slug.title()
    data = fetch_fn(f"https://api.lever.co/v0/postings/{slug}?mode=json")
    out: list[dict[str, str]] = []
    for job in (data if isinstance(data, list) else []):
        title = str(job.get("text") or "").strip()
        url = str(job.get("hostedUrl") or "").strip()
        if not title or not url.startswith(("http://", "https://")) or not INTERN_TITLE_RE.search(title):
            continue
        cats = job.get("categories") or {}
        loc_raw = str(cats.get("location") or "")
        wp = str(job.get("workplaceType") or "")
        out.append(_build_row(org, title, board, loc_raw, _parse_iso_date(job.get("createdAt")), url, "Lever", wp=wp))
    return out


def fetch_ashby_board(board: dict[str, Any], fetch_fn: Any = _fetch_json) -> list[dict[str, str]]:
    slug = board["slug"]
    org = board.get("organization") or slug.title()
    data = fetch_fn(f"https://api.ashbyhq.com/posting-api/job-board/{slug}")
    out: list[dict[str, str]] = []
    for job in (data.get("jobs", []) if isinstance(data, dict) else []):
        title = str(job.get("title") or "").strip()
        url = str(job.get("jobUrl") or job.get("applyUrl") or "").strip()
        if not title or not url.startswith(("http://", "https://")) or not INTERN_TITLE_RE.search(title):
            continue
        loc_raw = str(job.get("location") or "")
        wp = str(job.get("workplaceType") or "")
        out.append(_build_row(org, title, board, loc_raw, _parse_iso_date(job.get("publishedAt")), url, "Ashby", remote_flag=bool(job.get("isRemote")), wp=wp))
    return out


def fetch_smartrecruiters_board(board: dict[str, Any], fetch_fn: Any = _fetch_json) -> list[dict[str, str]]:
    slug = board["slug"]
    org = board.get("organization") or slug
    q_param = f"&q={urllib.parse.quote(str(board['query']))}" if board.get("query") else ""
    data = fetch_fn(f"https://api.smartrecruiters.com/v1/companies/{slug}/postings?limit=50{q_param}")
    out: list[dict[str, str]] = []
    for job in (data.get("content", []) if isinstance(data, dict) else []):
        title = str(job.get("name") or "").strip()
        jid = str(job.get("id") or "").strip()
        if not title or not jid or not INTERN_TITLE_RE.search(title):
            continue
        loc = job.get("location") or {}
        parts = [str(loc.get("city") or "").strip(), str(loc.get("country") or "").strip().upper()]
        loc_raw = ", ".join(p for p in parts if p)
        url = f"https://jobs.smartrecruiters.com/{slug}/{jid}"
        posted = _parse_iso_date(job.get("releasedDate"))
        out.append(_build_row(org, title, board, loc_raw, posted, url, "SmartRecruiters", remote_flag=bool(loc.get("remote"))))
    return out


def fetch_remotive(url: str, fetch_fn: Any = _fetch_json) -> list[dict[str, str]]:
    data = fetch_fn(url)
    out: list[dict[str, str]] = []
    for job in (data.get("jobs", []) if isinstance(data, dict) else []):
        title = str(job.get("title") or "").strip()
        apply_url = str(job.get("url") or "").strip()
        if not title or not apply_url.startswith(("http://", "https://")) or not INTERN_TITLE_RE.search(title):
            continue
        org = str(job.get("company_name") or "Remote Startup").strip()
        loc = str(job.get("candidate_required_location") or "Worldwide")
        posted = _parse_iso_date(job.get("publication_date"))
        out.append(_build_row(org, title, {"category": "Private Tech & Quant", "domain": "Remote Tech"}, loc, posted, apply_url, "Remotive", remote_flag=True))
    return out


def sync_global_opportunities(sources_path: Path, fetch_fn: Any = _fetch_json) -> dict[str, Any]:
    if not sources_path.exists():
        return {"rows": [], "errors": [], "fetched_total": 0}
    cfg = json.loads(sources_path.read_text(encoding="utf-8"))
    rows: list[dict[str, str]] = []
    errors: list[str] = []

    board_fetchers = (
        ("greenhouse_boards", fetch_greenhouse_board),
        ("lever_boards", fetch_lever_board),
        ("ashby_boards", fetch_ashby_board),
        ("smartrecruiters_boards", fetch_smartrecruiters_board),
    )
    for key, fn in board_fetchers:
        for board in cfg.get(key, []):
            try:
                rows.extend(fn(board, fetch_fn=fetch_fn))
            except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, ValueError, OSError) as exc:
                errors.append(f"{board.get('slug')}: {exc}")

    rem = cfg.get("remotive") or {}
    if rem.get("enabled") and rem.get("url"):
        try:
            rows.extend(fetch_remotive(rem["url"], fetch_fn=fetch_fn))
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, ValueError, OSError) as exc:
            errors.append(f"remotive: {exc}")

    return {"rows": rows, "errors": errors, "fetched_total": len(rows)}
