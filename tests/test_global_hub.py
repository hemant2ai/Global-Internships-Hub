import tempfile
import unittest
from datetime import date
from pathlib import Path

import filter_global
import issue_ingest
import notify_webhooks
import sync_global_live
import updater


class TestGlobalInternshipsHub(unittest.TestCase):
    def test_global_dataset_pillars_links_and_fully_funded_filter(self) -> None:
        rows = [updater.normalize_row(r) for r in updater.load_csv(updater.CSV_PATH)]
        cats = {r["Category"] for r in rows}
        for expected in (
            "Top Universities & Labs",
            "UN & Top NGOs",
            "Global Govts & Agencies",
            "Private Tech & Quant",
        ):
            self.assertIn(expected, cats)
        self.assertEqual(len(cats), 4)
        self.assertGreaterEqual(len(rows), 75)
        uni_count = sum(1 for r in rows if r["Category"] == "Top Universities & Labs")
        self.assertGreaterEqual(uni_count, 45)
        for r in rows:
            self.assertTrue(r["Application Link"].startswith(("http://", "https://")), f"Invalid link: {r}")

        funded = filter_global.filter_opportunities(fully_funded_only=True)
        self.assertGreaterEqual(len(funded), 20)
        self.assertIn("Masters", updater.infer_degree_levels("Enrolled Masters or PhD Students"))
        self.assertEqual(updater.infer_domain_group("AI / ML & Security"), "AI, CS & Data")

    def test_status_and_month_parsing(self) -> None:
        self.assertEqual(updater.parse_open_months("Nov - Jan"), [1, 11, 12])
        self.assertEqual(updater.compute_status({"Open Window": "Nov - Jan", "Deadline": "Seasonal"}, today=date(2026, 11, 20)), "Open Now")
        self.assertEqual(updater.compute_status({"Open Window": "Year-Round", "Deadline": "Rolling"}), "Rolling")

    def test_region_visa_inference_and_mocked_ats(self) -> None:
        def fake_fetch(url: str):
            return {
                "jobs": [
                    {"title": "Backend Software Intern", "absolute_url": "https://boards.greenhouse.io/stripe/jobs/1", "location": {"name": "Dublin, Ireland"}},
                    {"title": "Global Remote ML Fellow", "absolute_url": "https://boards.greenhouse.io/stripe/jobs/2", "location": {"name": "Remote"}},
                ]
            }

        res = sync_global_live.fetch_greenhouse_board({"slug": "stripe", "organization": "Stripe"}, fetch_fn=fake_fetch)
        self.assertEqual(len(res), 2)
        self.assertEqual(res[0]["Region"], "Europe")
        self.assertEqual(res[1]["Visa/Citizenship Rule"], "No Visa Needed (Remote)")

    def test_ics_rss_issue_ingest_and_templates(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            csv_p = tdir / "Global_Internships.csv"
            ics_p = tdir / "internships.ics"
            rss_p = tdir / "feed.xml"
            body = (
                "### Organization / University / Agency\nNTU Singapore\n\n"
                "### Program / Internship Title\nGlobal Summer Research\n\n"
                "### Category\nTop Universities & Labs\n\n"
                "### Region\nAsia-Pacific\n\n"
                "### Location\nSingapore\n\n"
                "### Mode\nOnsite\n\n"
                "### Visa / Citizenship Eligibility\nOpen Globally\n\n"
                "### Open Window / Months\nNov - Jan\n\n"
                "### Funding / Stipend\nFully Funded\n\n"
                "### Official Application Link (https://...)\nhttps://www.ntu.edu.sg\n"
            )
            added = issue_ingest.ingest_submission(body, csv_path=csv_p)
            self.assertEqual(added["Organization"], "NTU Singapore")
            with self.assertRaises(ValueError):
                issue_ingest.ingest_submission(body, csv_path=csv_p)

            updater.generate_ics_calendar([added], ics_path=ics_p, year=2026)
            self.assertIn("NTU Singapore", ics_p.read_text(encoding="utf-8"))

            rolling = {**added, "Status": "Rolling"}
            updater.generate_rss_feed([rolling], rss_path=rss_p)
            self.assertIn("NTU Singapore", rss_p.read_text(encoding="utf-8"))

            msg = notify_webhooks.build_digest_message(
                {"as_of_date": "2026-11-28", "total": 1, "fully_funded_count": 1, "opportunities": [rolling]}
            )
            self.assertIn("NTU Singapore", msg)
            self.assertGreaterEqual(len(updater._load_templates()), 4)


if __name__ == "__main__":
    unittest.main()
