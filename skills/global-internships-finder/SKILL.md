---
name: global-internships-finder
description: Search international internships & research fellowships across top universities (CERN, ETH, EPFL, Mitacs, OIST, Max Planck), UN agencies/NGOs, world governments, and live tech ATS boards with visa & full-funding filters.
---

# Global Internships Finder Skill

Use this skill when helping students worldwide find funded international research fellowships, UN/NGO internships, foreign government traineeships, or visa-friendly global tech internships.

## Commands
1. **Filter by funding, region, visa eligibility, or month:**
   ```bash
   python filter_global.py --fully-funded
   python filter_global.py --category "UN" --paid-only
   python filter_global.py --region Europe --month Nov
   ```
2. **Sync live global ATS feeds + rebuild `.ics` calendar & RSS feed:**
   ```bash
   python updater.py
   ```
3. **Preview Discord/Telegram digest:**
   ```bash
   python notify_webhooks.py --dry-run
   ```
