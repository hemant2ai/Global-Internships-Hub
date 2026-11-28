"""Validate and merge community GitHub Issue internship submissions into Global_Internships.csv."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from updater import CSV_PATH, load_csv, normalize_row, run_update, write_csv


def parse_issue_form(body: str) -> dict[str, str]:
    sections = re.split(r"(?m)^###\s+", body or "")
    parsed: dict[str, str] = {}
    for sec in sections:
        if not sec.strip():
            continue
        lines = sec.strip().splitlines()
        parsed[lines[0].strip().lower()] = "\n".join(
            ln.strip() for ln in lines[1:] if ln.strip() and ln.strip() != "_No response_"
        )
    return parsed


def ingest_submission(body: str, *, csv_path: Path = CSV_PATH) -> dict[str, str]:
    f = parse_issue_form(body)
    org = f.get("organization / university / agency", "").strip()
    role = f.get("program / internship title", "").strip()
    link = f.get("official application link (https://...)", "").strip()
    if not org or not role or not link.startswith(("http://", "https://")):
        raise ValueError("Organization, Program Title, and valid HTTP/HTTPS link are required.")

    existing = load_csv(csv_path)
    for r in existing:
        if r["Organization"].strip().lower() == org.lower() and r["Program/Role"].strip().lower() == role.lower():
            raise ValueError(f"Duplicate entry already exists for {org} — {role}.")

    new_row = normalize_row(
        {
            "Organization": org,
            "Program/Role": role,
            "Category": f.get("category", "Top Universities & Labs"),
            "Domain": f.get("domain / field", "Research / Policy / Tech"),
            "Region": f.get("region", "Europe"),
            "Location": f.get("location", "See Portal"),
            "Mode": f.get("mode", "Onsite"),
            "Visa/Citizenship Rule": f.get("visa / citizenship eligibility", "Open Globally"),
            "Eligibility": f.get("academic eligibility", "UG / Masters / PhD"),
            "Open Window": f.get("open window / months", "Nov - Jan"),
            "Deadline": f.get("deadline (yyyy-mm-dd / seasonal / rolling)", "Seasonal"),
            "Funding/Stipend": f.get("funding / stipend", "Paid"),
            "Perks": "Community Verified Submission",
            "Application Link": link,
            "Source": "Community Issue",
        }
    )
    existing.append(new_row)
    write_csv(existing, csv_path)
    return new_row


def main() -> None:
    parser = argparse.ArgumentParser(description="Ingest international internship Issue form.")
    parser.add_argument("--body", required=True)
    args = parser.parse_args()
    added = ingest_submission(args.body)
    run_update(sync_network=False)
    print(f"Added {added['Organization']} — {added['Program/Role']}")


if __name__ == "__main__":
    main()
