"""Central updater for Global Internships Hub: live ATS sync, visa/funding flags, .ics, RSS 2.0 & README."""

from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as xml_escape

from link_checker import check_links_health
from sync_global_live import sync_global_opportunities

REPO_ROOT = Path(__file__).resolve().parent
CSV_PATH = REPO_ROOT / "Global_Internships.csv"
JSON_PATH = REPO_ROOT / "data" / "global_internships.json"
VISA_PATH = REPO_ROOT / "data" / "visa_and_funding_guide.json"
FACULTY_PATH = REPO_ROOT / "data" / "university_faculty_portals.json"
LINK_HEALTH_PATH = REPO_ROOT / "data" / "link_health.json"
TEMPLATES_DIR = REPO_ROOT / "templates"
ICS_PATH = REPO_ROOT / "assets" / "internships.ics"
RSS_PATH = REPO_ROOT / "assets" / "feed.xml"
SOURCES_PATH = REPO_ROOT / "sources.json"
README_PATH = REPO_ROOT / "README.md"

FIELDNAMES = [
    "Organization",
    "Program/Role",
    "Category",
    "Domain",
    "Region",
    "Location",
    "Mode",
    "Visa/Citizenship Rule",
    "Eligibility",
    "Open Window",
    "Deadline",
    "Funding/Stipend",
    "Perks",
    "Application Link",
    "Status",
    "Source",
]

MONTH_MAP = {
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6,
    "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12,
}

STATS_START = "<!-- LIVE_STATS:START -->"
STATS_END = "<!-- LIVE_STATS:END -->"
CAT_START = "<!-- CATEGORY_BREAKDOWN:START -->"
CAT_END = "<!-- CATEGORY_BREAKDOWN:END -->"
TABLE_START = "<!-- LIVE_TABLE:START -->"
TABLE_END = "<!-- LIVE_TABLE:END -->"


def parse_open_months(open_window: str) -> list[int]:
    text = (open_window or "").strip().lower()
    if not text or any(k in text for k in ("year-round", "year round", "rolling", "live opening")):
        return list(range(1, 13))

    months: set[int] = set()
    for m_start, m_end in re.findall(r"\b([a-z]{3})\s*[-–/]\s*([a-z]{3})\b", text):
        if m_start in MONTH_MAP and m_end in MONTH_MAP:
            s, e = MONTH_MAP[m_start], MONTH_MAP[m_end]
            cur = s
            while True:
                months.add(cur)
                if cur == e:
                    break
                cur = 1 if cur == 12 else cur + 1

    for tok in re.findall(r"\b([a-z]{3})\b", text):
        if tok in MONTH_MAP:
            months.add(MONTH_MAP[tok])

    return sorted(months) if months else list(range(1, 13))


def compute_status(row: dict[str, str], today: date | None = None) -> str:
    ref = today or datetime.now(timezone.utc).date()
    dl = (row.get("Deadline") or "").strip()
    win = (row.get("Open Window") or "").strip()
    if dl.lower() == "rolling":
        return "Rolling"
    if re.match(r"^\d{4}-\d{2}-\d{2}$", dl):
        dl_date = datetime.strptime(dl, "%Y-%m-%d").date()
        if dl_date < ref:
            return "Expired"
        return "Closing Soon" if (dl_date - ref).days <= 14 else "Open Now"

    open_months = parse_open_months(win)
    if len(open_months) < 12 and ref.month in open_months:
        return "Open Now"
    if dl.lower() == "seasonal" or len(open_months) < 12:
        return "Seasonal Window"
    return "Rolling"


def is_paid(text: str) -> bool:
    low = (text or "").lower()
    return bool(low) and "unpaid" not in low


def is_fully_funded(text: str) -> bool:
    return "fully funded" in (text or "").lower()


def normalize_row(row: dict[str, Any], today: date | None = None) -> dict[str, str]:
    cleaned = {col: str(row.get(col) or "").strip() for col in FIELDNAMES}
    if not cleaned["Source"]:
        cleaned["Source"] = "Curated"
    cleaned["Status"] = compute_status(cleaned, today=today)
    return cleaned


def load_csv(csv_path: Path = CSV_PATH) -> list[dict[str, str]]:
    if not csv_path.exists():
        return []
    with csv_path.open("r", newline="", encoding="utf-8") as fh:
        return [dict(r) for r in csv.DictReader(fh) if any(str(v or "").strip() for v in r.values())]


def write_csv(rows: list[dict[str, str]], csv_path: Path = CSV_PATH) -> None:
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    with csv_path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDNAMES)
        w.writeheader()
        for r in rows:
            w.writerow({col: r.get(col, "") for col in FIELDNAMES})


def generate_ics_calendar(rows: list[dict[str, str]], ics_path: Path = ICS_PATH, *, year: int | None = None) -> Path:
    target_year = year or datetime.now(timezone.utc).year
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//Global-Internships-Hub//EN",
        "CALSCALE:GREGORIAN",
        "X-WR-CALNAME:Global Internships & Fellowships Deadlines",
    ]
    for idx, row in enumerate(rows, start=1):
        months = parse_open_months(row.get("Open Window", ""))
        if len(months) == 12:
            continue
        dt_str = f"{target_year}{months[0]:02d}01"
        lines.extend(
            [
                "BEGIN:VEVENT",
                f"UID:global-intern-{idx}-{dt_str}@hemant2ai",
                f"DTSTART;VALUE=DATE:{dt_str}",
                f"DTEND;VALUE=DATE:{dt_str}",
                f"SUMMARY:[Apply Window] {row['Organization']} - {row['Program/Role']}",
                f"DESCRIPTION:Funding: {row['Funding/Stipend']} | Visa: {row['Visa/Citizenship Rule']} | Portal: {row['Application Link']}",
                f"URL:{row['Application Link']}",
                "END:VEVENT",
            ]
        )
    lines.append("END:VCALENDAR")
    ics_path.parent.mkdir(parents=True, exist_ok=True)
    ics_path.write_text("\r\n".join(lines) + "\r\n", encoding="utf-8")
    return ics_path


def generate_rss_feed(rows: list[dict[str, str]], rss_path: Path = RSS_PATH, *, max_items: int = 45) -> Path:
    now_rfc = datetime.now(timezone.utc).strftime("%a, %d %b %Y %H:%M:%S +0000")
    featured = [r for r in rows if r["Status"] in ("Open Now", "Rolling", "Closing Soon")][:max_items]
    items_xml: list[str] = []
    for r in featured:
        title = xml_escape(f"[{r['Category']}] {r['Organization']} — {r['Program/Role']}")
        desc = xml_escape(f"Region: {r['Region']} | Visa: {r['Visa/Citizenship Rule']} | Funding: {r['Funding/Stipend']}")
        guid = xml_escape(f"{r['Organization']}::{r['Program/Role']}")
        items_xml.append(
            f"    <item>\n"
            f"      <title>{title}</title>\n"
            f"      <link>{xml_escape(r['Application Link'])}</link>\n"
            f"      <guid isPermaLink=\"false\">{guid}</guid>\n"
            f"      <description>{desc}</description>\n"
            f"      <pubDate>{now_rfc}</pubDate>\n"
            f"    </item>"
        )
    rss_doc = (
        '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0">\n  <channel>\n'
        "    <title>Global Internships Hub — Universities, UN/NGOs, Govts &amp; Tech</title>\n"
        "    <link>https://hemant2ai.github.io/Global-Internships-Hub/</link>\n"
        "    <description>Auto-updated international internships across universities, UN agencies, NGOs, global governments &amp; live tech boards.</description>\n"
        f"    <lastBuildDate>{now_rfc}</lastBuildDate>\n"
        + "\n".join(items_xml)
        + "\n  </channel>\n</rss>\n"
    )
    rss_path.parent.mkdir(parents=True, exist_ok=True)
    rss_path.write_text(rss_doc, encoding="utf-8")
    return rss_path


def _load_json_list(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except json.JSONDecodeError:
        return []


def _load_templates(t_dir: Path = TEMPLATES_DIR) -> list[dict[str, str]]:
    if not t_dir.exists():
        return []
    return [
        {"filename": p.name, "title": p.stem.replace("_", " ").title(), "content": p.read_text(encoding="utf-8")}
        for p in sorted(t_dir.iterdir())
        if p.is_file() and p.suffix in (".txt", ".md")
    ]


def infer_degree_levels(elig_text: str) -> list[str]:
    low = (elig_text or "").lower()
    levels: list[str] = []
    if any(k in low for k in ("ug", "b.sc", "b.tech", "bachelor", "undergrad", "sophomore", "junior", "senior", "2+", "3+", "all students", "universit", "credits")):
        levels.append("UG")
    if any(k in low for k in ("pg", "master", "m.sc", "m.tech", "graduate", "mba")):
        levels.append("Masters")
    if "phd" in low or "doctoral" in low:
        levels.append("PhD")
    if any(k in low for k in ("recent grad", "graduates")):
        levels.append("Recent Grad")
    return levels or ["UG", "Masters"]


def infer_domain_group(domain_text: str) -> str:
    low = (domain_text or "").lower()
    if any(k in low for k in ("ai", "ml", "computer science", "cs", "cyber", "cloud", "software", "data", "security", "informatics", "open source", "rust", "api")):
        return "AI, CS & Data"
    if any(k in low for k in ("physics", "quantum", "space", "aerospace", "robotics", "planetary", "particle", "math")):
        return "Physics, Space & Robotics"
    if any(k in low for k in ("bio", "health", "medicine", "neuro", "life science", "epidemiology", "marine", "climate")):
        return "Bio, Health & Climate"
    if any(k in low for k in ("policy", "law", "economics", "human", "trade", "diplomacy", "development")):
        return "Policy, Econ & Law"
    if any(k in low for k in ("quant", "finance", "consulting", "strategy", "banking")):
        return "Quant, Finance & Strategy"
    return "Engineering & Interdisciplinary"


def has_housing(row: dict[str, str]) -> bool:
    low = f"{row.get('Funding/Stipend', '')} {row.get('Perks', '')}".lower()
    return is_fully_funded(row.get("Funding/Stipend", "")) or any(
        k in low for k in ("housing", "dorm", "dorms", "apartment", "guest house", "accomm", "relocation")
    )


def has_airfare(row: dict[str, str]) -> bool:
    low = f"{row.get('Funding/Stipend', '')} {row.get('Perks', '')}".lower()
    return is_fully_funded(row.get("Funding/Stipend", "")) or any(
        k in low for k in ("flight", "flights", "airfare", "travel", "relocation")
    )


def infer_lor_estimate(row: dict[str, str]) -> str:
    cat = row.get("Category", "")
    if "Universities" in cat:
        return "2 LORs"
    if "UN" in cat or "Govts" in cat:
        return "1–2 Refs"
    return "0 (CV / PRs)"


def infer_clusters(row: dict[str, str]) -> list[str]:
    text = f"{row.get('Organization', '')} {row.get('Program/Role', '')} {row.get('Perks', '')} {row.get('Visa/Citizenship Rule', '')} {row.get('Open Window', '')}".lower()
    clusters: list[str] = []
    if "amgen" in text:
        clusters.append("amgen")
    if row.get("Region") in ("Europe", "UK") and ("no ielts" in text or "open globally" in text) and "Universities" in row.get("Category", ""):
        clusters.append("zero_ielts_swiss_eu")
    if any(k in text for k in ("direct pi", "caltech", "max planck", "ista", "inria", "kaust", "nus", "ntu", "kth", "utoronto", "oxford")):
        clusters.append("cold_pi")
    if row.get("Mode") == "Remote" or any(k in text for k in ("gsoc", "lfx", "outreachy", "mlh", "no visa")):
        clusters.append("zero_visa_remote")
    return clusters


def _load_link_health(path: Path = LINK_HEALTH_PATH) -> dict[str, Any]:
    if not path.exists():
        return {"checked_at": "", "total_urls": 0, "summary": {}, "urls": {}}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {"checked_at": "", "total_urls": 0, "summary": {}, "urls": {}}
    except json.JSONDecodeError:
        return {"checked_at": "", "total_urls": 0, "summary": {}, "urls": {}}


def write_json_export(
    rows: list[dict[str, str]],
    json_path: Path = JSON_PATH,
    today: date | None = None,
    link_health: dict[str, Any] | None = None,
) -> dict[str, Any]:
    ref = today or datetime.now(timezone.utc).date()
    lh = link_health if link_health is not None else _load_link_health()
    url_map = lh.get("urls") or {}
    cat_counts = Counter(r["Category"] for r in rows)
    reg_counts = Counter(r["Region"] for r in rows)
    st_counts = Counter(r["Status"] for r in rows)
    paid_count = sum(1 for r in rows if is_paid(r["Funding/Stipend"]))
    fully_funded_count = sum(1 for r in rows if is_fully_funded(r["Funding/Stipend"]))

    enriched: list[dict[str, Any]] = []
    domain_counts: Counter[str] = Counter()
    cluster_counts: Counter[str] = Counter()
    for r in rows:
        d_group = infer_domain_group(r.get("Domain", ""))
        domain_counts[d_group] += 1
        c_tags = infer_clusters(r)
        for ct in c_tags:
            cluster_counts[ct] += 1
        link = r.get("Application Link", "")
        l_status = (url_map.get(link) or {}).get("status", "unchecked")
        enriched.append(
            {
                **r,
                "open_months": parse_open_months(r.get("Open Window", "")),
                "is_paid": is_paid(r["Funding/Stipend"]),
                "is_fully_funded": is_fully_funded(r["Funding/Stipend"]),
                "housing_included": has_housing(r),
                "airfare_covered": has_airfare(r),
                "lor_estimate": infer_lor_estimate(r),
                "cluster_tags": c_tags,
                "link_status": l_status,
                "degree_levels": infer_degree_levels(r.get("Eligibility", "")),
                "domain_group": d_group,
                "no_ielts_friendly": "no ielts" in f"{r.get('Eligibility','')} {r.get('Perks','')}".lower() or "open globally" in r.get("Visa/Citizenship Rule", "").lower(),
            }
        )

    payload = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "as_of_date": ref.isoformat(),
        "total": len(rows),
        "paid_count": paid_count,
        "fully_funded_count": fully_funded_count,
        "status_counts": dict(st_counts),
        "category_counts": dict(cat_counts),
        "region_counts": dict(reg_counts),
        "domain_counts": dict(domain_counts),
        "cluster_counts": dict(cluster_counts),
        "link_health": {
            "checked_at": lh.get("checked_at", ""),
            "total_urls": lh.get("total_urls", 0),
            "summary": lh.get("summary", {}),
        },
        "visa_guide": _load_json_list(VISA_PATH),
        "faculty_portals": _load_json_list(FACULTY_PATH),
        "templates": _load_templates(),
        "opportunities": enriched,
    }
    json_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return payload


def _replace_block(text: str, start: str, end: str, body: str) -> str:
    pat = re.compile(rf"{re.escape(start)}.*?{re.escape(end)}", re.DOTALL)
    rep = f"{start}\n{body}\n{end}"
    return pat.sub(rep, text, count=1) if pat.search(text) else text


def _md_safe(val: str) -> str:
    return (val or "").replace("|", "\\|").replace("\n", " ").strip()


def update_readme(rows: list[dict[str, str]], payload: dict[str, Any], readme_path: Path = README_PATH) -> None:
    if not readme_path.exists():
        return
    content = readme_path.read_text(encoding="utf-8")
    cats = payload["category_counts"]

    stats_md = (
        f"_Last auto-sync: `{payload['generated_at']}` • **{payload['total']} Global Opportunities** • "
        f"**{payload['fully_funded_count']} Fully Funded (Flights+Housing)** • **{payload['paid_count']} Paid**_"
    )
    content = _replace_block(content, STATS_START, STATS_END, stats_md)

    cat_lines = [
        "| Category | Count | Key Institutions |",
        "|---|---:|---|",
        f"| **Top Universities & Labs** | {cats.get('Top Universities & Labs', 0)} | CERN, ETH Zurich, EPFL, INSAIT, CISPA, Aalto, DESY, INRIA, Max Planck, ISTA, CMU RISS, Caltech, WHOI, LPI, Mitacs, KAUST, MBZUAI, OIST, NII, UTokyo, Kyoto, A*STAR SIPGA, NUS/NTU, CUHK/HKUST/HKU, Westlake, Tsinghua, Amgen Scholars |",
        f"| **UN & Top NGOs** | {cats.get('UN & Top NGOs', 0)} | UNDP, UN Women, World Bank, IMF, WHO, ADB, OECD, WTO, Amnesty, HRW, WWF, Gates Foundation, MSF |",
        f"| **Global Govts & Agencies** | {cats.get('Global Govts & Agencies', 0)} | EU Blue Book, European Parliament Schuman, ESA Space, NASA I², METI Japan, Alan Turing Institute UK |",
        f"| **Private Tech & Quant** | {cats.get('Private Tech & Quant', 0)} | Google, Microsoft, NVIDIA, Jane Street, Citadel, McKinsey/BCG, Goldman, GSoC/LFX/Outreachy + Live ATS Feeds |",
    ]
    content = _replace_block(content, CAT_START, CAT_END, "\n".join(cat_lines))

    tbl_lines = [
        "| Category | Organization | Program / Role | Region | Visa / Eligibility Rule | Funding | Status | Apply |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        link = r["Application Link"]
        app = f"[Portal]({link})" if link.startswith(("http://", "https://")) else _md_safe(link)
        tbl_lines.append(
            f"| `{_md_safe(r['Category'])}` | **{_md_safe(r['Organization'])}** | {_md_safe(r['Program/Role'])} | "
            f"{_md_safe(r['Region'])} | {_md_safe(r['Visa/Citizenship Rule'])} | {_md_safe(r['Funding/Stipend'])} | `{_md_safe(r['Status'])}` | {app} |"
        )
    content = _replace_block(content, TABLE_START, TABLE_END, "\n".join(tbl_lines))
    readme_path.write_text(content, encoding="utf-8")


def run_update(*, sync_network: bool = True, check_links: bool = False, today: date | None = None) -> dict[str, Any]:
    ref_date = today or datetime.now(timezone.utc).date()
    raw_rows = load_csv()
    live_sources = {"Greenhouse", "Lever", "Ashby", "SmartRecruiters", "Remotive"}
    preserved = [normalize_row(r, today=ref_date) for r in raw_rows if r.get("Source") not in live_sources]
    previous_live = [normalize_row(r, today=ref_date) for r in raw_rows if r.get("Source") in live_sources]

    sync_errors: list[str] = []
    if sync_network:
        live_res = sync_global_opportunities(SOURCES_PATH)
        sync_errors = live_res["errors"]
        live_rows = [normalize_row(r, today=ref_date) for r in live_res["rows"]]
    else:
        live_rows = previous_live

    seen: set[tuple[str, str]] = set()
    merged: list[dict[str, str]] = []
    for item in [*preserved, *live_rows]:
        key = (item["Organization"].lower(), item["Program/Role"].lower())
        if key in seen:
            continue
        seen.add(key)
        merged.append(item)

    link_health = check_links_health(merged, LINK_HEALTH_PATH) if check_links else _load_link_health()

    write_csv(merged)
    payload = write_json_export(merged, today=ref_date, link_health=link_health)
    generate_ics_calendar(merged, year=ref_date.year)
    generate_rss_feed(merged)
    update_readme(merged, payload)
    payload["sync_errors"] = sync_errors
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(description="Update Global Internships Hub.")
    parser.add_argument("--no-sync", action="store_true", help="Rebuild from local CSV without hitting external ATS APIs.")
    parser.add_argument("--check-links", action="store_true", help="Verify application URLs concurrently and update link_health.json.")
    args = parser.parse_args()
    res = run_update(sync_network=not args.no_sync, check_links=args.check_links)
    print(
        f"Synced {res['total']} global opportunities ({res['fully_funded_count']} fully funded, {res['paid_count']} paid) | "
        f"Categories: {res['category_counts']} | Live errors: {len(res['sync_errors'])}"
    )


if __name__ == "__main__":
    main()
