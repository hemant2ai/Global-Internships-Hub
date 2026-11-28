"""Filter Global Internships dataset by category, region, visa rule, funding tier, month, or keyword."""

from __future__ import annotations

import argparse

from updater import CSV_PATH, MONTH_MAP, is_fully_funded, is_paid, load_csv, normalize_row, parse_open_months


def filter_opportunities(
    *,
    category: str = "",
    region: str = "",
    visa: str = "",
    fully_funded_only: bool = False,
    paid_only: bool = False,
    month: str = "",
    search: str = "",
) -> list[dict[str, str]]:
    rows = [normalize_row(r) for r in load_csv(CSV_PATH)]
    target_mo = MONTH_MAP.get(month.strip().lower()[:3]) if month.strip() else None

    out: list[dict[str, str]] = []
    for r in rows:
        if category and category.lower() not in r["Category"].lower():
            continue
        if region and region.lower() not in r["Region"].lower():
            continue
        if visa and visa.lower() not in r["Visa/Citizenship Rule"].lower():
            continue
        if fully_funded_only and not is_fully_funded(r["Funding/Stipend"]):
            continue
        if paid_only and not is_paid(r["Funding/Stipend"]):
            continue
        if target_mo and target_mo not in parse_open_months(r.get("Open Window", "")):
            continue
        if search and search.lower() not in " ".join(r.values()).lower():
            continue
        out.append(r)
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description="Search Global Internships Hub.")
    parser.add_argument("--category", default="")
    parser.add_argument("--region", default="")
    parser.add_argument("--visa", default="")
    parser.add_argument("--fully-funded", action="store_true")
    parser.add_argument("--paid-only", action="store_true")
    parser.add_argument("--month", default="")
    parser.add_argument("--search", default="")
    args = parser.parse_args()

    res = filter_opportunities(
        category=args.category,
        region=args.region,
        visa=args.visa,
        fully_funded_only=args.fully_funded,
        paid_only=args.paid_only,
        month=args.month,
        search=args.search,
    )
    print(f"Found {len(res)} matching international opportunities:")
    for r in res:
        print(f"- [{r['Category']} | {r['Region']}] {r['Organization']} — {r['Program/Role']} ({r['Funding/Stipend']}) -> {r['Application Link']}")


if __name__ == "__main__":
    main()
