# Global Internships Hub — Universities, UN/NGOs, Govts & Live Tech

![Global Internships Hub Banner](assets/global_banner.svg)

An **auto-updating international internships & research fellowships hub** spanning **Top Global Universities** (CERN, ETH Zurich, EPFL, Mitacs Canada, OIST Japan, Max Planck, Caltech, Amgen Scholars, UTokyo, NUS/NTU, Oxford/Cambridge), **UN & Top NGOs** (UNDP, UN Women, World Bank, IMF, WHO, ADB, OECD, WTO, Amnesty, HRW, WWF, Gates Foundation, MSF), **Global Governments** (EU Blue Book, European Parliament Schuman, ESA Space, NASA I², METI Japan, Alan Turing Institute UK), and **Private Tech / Quant / Open Source** (`Global_Internships.csv` + live ATS boards synced every 6 hours).

<!-- LIVE_STATS:START -->
_Last auto-sync: `2026-11-28T18:26:18Z` • **135 Global Opportunities** • **13 Fully Funded (Flights+Housing)** • **134 Paid**_
<!-- LIVE_STATS:END -->

---

## Coverage by Institutional Pillar

<!-- CATEGORY_BREAKDOWN:START -->
| Category | Count | Key Institutions |
|---|---:|---|
| **Top Universities & Labs** | 17 | CERN, ETH Zurich, EPFL, Mitacs Canada, OIST Japan, Max Planck, Caltech, Amgen, UTokyo, NUS/NTU, Oxford |
| **UN & Top NGOs** | 12 | UNDP, UN Women, World Bank, IMF, WHO, ADB, OECD, WTO, Amnesty, HRW, WWF, Gates Foundation, MSF |
| **Global Govts & Agencies** | 6 | EU Blue Book, European Parliament Schuman, ESA Space, NASA I², METI Japan, Alan Turing Institute UK |
| **Private Tech & Quant** | 100 | Google, Microsoft, NVIDIA, Jane Street, Citadel, McKinsey/BCG, Goldman, GSoC/LFX/Outreachy + Live ATS Feeds |
<!-- CATEGORY_BREAKDOWN:END -->

---

## What Makes This Portal Complete (Beyond Basic Lists)

Read the 5-step international applicant guide in **[TUTORIAL.md](TUTORIAL.md)**.

1. **Visa / Citizenship Trap Filter + Full-Funding Tracker:**
   - Clearly tags **`Fully Funded (Flights + Housing + Stipend)`**, **`No Visa Needed (Remote)`**, **`Open Globally`**, and **`Partner / Member Quotas`** (e.g., warning applicants early on DAAD RISE / NASA OSTEM vs CERN / ETH / EPFL / OIST / UNDP).
2. **6-Hourly Live ATS Sync (`sync_global_live.py` + GitHub Actions):**
   - Pulls live global internships from **Stripe, Databricks, Figma, Cloudflare, Datadog, MongoDB, GitLab, Canonical, Spotify, Notion, Linear, Supabase, Perplexity, Replit & Remotive** with region & visa inference.
3. **12-Month Calendar, `.ics` Deadline Alerts & RSS 2.0 Feed:**
   - Import [assets/internships.ics](assets/internships.ics) straight into Google/Apple Calendar (CERN, ETH, EPFL & IMF close Nov–Jan!), or subscribe Discord/Telegram to [assets/feed.xml](assets/feed.xml) / `notify_webhooks.py`.
4. **Master Job-Portal Web Dashboard (`index.html`):**
   - Quick chips, multi-column Region/Visa/Month filters, Inline `Save / Applied ✓ / Note` Tracker, Passport & International Academic Docs Readiness Checklist, Visa Guide + Faculty Directories, and Templates Vault ([templates/](templates/)).
5. **Community Issue Submissions (`.github/ISSUE_TEMPLATE/submit_internship.yml`) + AI Agent Skill (`skills/global-internships-finder/SKILL.md`).**

---

## Quick Start
- **Web Portal:** Double-click `start_portal.bat` or open GitHub Pages (`https://hemant2ai.github.io/Global-Internships-Hub/`).
- **CLI Usage:**
  ```bash
  # Sync live ATS boards + rebuild JSON, .ics, RSS & README
  python updater.py

  # Find Fully Funded programs open globally
  python filter_global.py --fully-funded --visa "Open Globally"

  # Run unit tests
  python -m unittest discover -s tests -v
  ```

---

## Global Master Directory (Auto-Updated)

<!-- LIVE_TABLE:START -->
| Category | Organization | Program / Role | Region | Visa / Eligibility Rule | Funding | Status | Apply |
|---|---|---|---|---|---|---|---|
| `Top Universities & Labs` | **CERN** | Summer Student & Openlab Programme | Europe | Open Globally (Member & Non-Member Quotas) | Fully Funded (CHF ~90/day + Travel + Insurance) | `Open Now` | [Portal](https://careers.cern) |
| `Top Universities & Labs` | **ETH Zurich** | Student Summer Research Fellowship (CS) | Europe | Open Globally (Visa Support Provided) | Fully Funded (CHF ~4000 Total + Travel + Visa) | `Open Now` | [Portal](https://inf.ethz.ch/studies/summer-research-fellowship.html) |
| `Top Universities & Labs` | **EPFL** | Summer@EPFL & Life Sciences SSRP | Europe | Open Globally (All Nationalities Eligible) | Fully Funded (CHF 1700/mo + Housing + Flight) | `Open Now` | [Portal](https://summer.epfl.ch) |
| `Top Universities & Labs` | **Mitacs** | Mitacs Globalink Research Internship (GRI) | North America | Open to Eligible Partner Countries (Incl. India/Brazil/Mexico/UK/Germany) | Fully Funded (Airfare + Stipend + Housing Support) | `Seasonal Window` | [Portal](https://www.mitacs.ca) |
| `Top Universities & Labs` | **OIST (Okinawa Inst. of Science & Tech)** | OIST Research Internship Programme | Asia-Pacific | Open Globally (Visa & Flight Arranged) | Fully Funded (JPY 2400/day + Free Apartment + Flight) | `Seasonal Window` | [Portal](https://www.oist.jp/admissions/research-internships) |
| `Top Universities & Labs` | **Max Planck Institutes** | Max Planck Summer Internships (MPI-SWS / IS / INF) | Europe | Open Globally (All Nationalities) | Fully Funded (Monthly Stipend + Housing + Travel) | `Seasonal Window` | [Portal](https://www.mpg.de/en) |
| `Top Universities & Labs` | **ISTA (Inst. of Science & Technology Austria)** | ISTA Scientific Research Internships | Europe | Open Globally (Residence Support) | Paid (EUR ~1150+/month Monthly Salary) | `Rolling` | [Portal](https://phd.ista.ac.at) |
| `Top Universities & Labs` | **Caltech** | SURF & WAVE Research Fellowships | North America | Open Globally (SURF Sponsor Route Exists) | Fully Funded (USD 7000 - 7740 Total) | `Seasonal Window` | [Portal](https://sfp.caltech.edu) |
| `Top Universities & Labs` | **Amgen Scholars Program** | Amgen Scholars Global (Harvard/ETH/Cambridge/UTokyo/NUS) | Global / Remote | Regional Quotas (Asia Track Open Across Asia; EU Track Across Europe) | Fully Funded (Stipend + Housing + Flights + Symposium) | `Open Now` | [Portal](https://amgenscholars.com) |
| `Top Universities & Labs` | **University of Tokyo** | UTRIP (Research Internship Program) | Asia-Pacific | Open Globally (Non-Japanese Universities) | Fully Funded (Stipend + Travel + Housing) | `Seasonal Window` | [Portal](https://www.s.u-tokyo.ac.jp/en/utrip) |
| `Top Universities & Labs` | **DAAD Germany** | DAAD RISE Germany & RISE Worldwide | Europe | RISE Germany: US/Canada/UK/Ireland Citizen or Student | Fully Funded (EUR ~934/mo + Health/Travel) | `Open Now` | [Portal](https://www.daad.de/rise/en/rise-germany) |
| `Top Universities & Labs` | **KAIST & SNU (South Korea)** | KAIST Global Summer Research / GKS Fellowship | Asia-Pacific | Open Globally (ASEAN/India/Global Programs) | Paid (KRW Living Allowance + Housing Varies) | `Seasonal Window` | [Portal](https://www.kaist.ac.kr) |
| `Top Universities & Labs` | **NUS & NTU (Singapore)** | SERIUS / NTU India Connect & Global Research | Asia-Pacific | Open to Partner Univs & International Applicants | Paid (SGD 1500+/mo or Housing Subsidy) | `Open Now` | [Portal](https://www.nus.edu.sg) |
| `Top Universities & Labs` | **Academia Sinica & NTHU (Taiwan)** | TIGP-IIP (International Internship Program) | Asia-Pacific | Open Globally (English Taught) | Fully Funded (NTD 30000/mo + Roundtrip Airfare) | `Seasonal Window` | [Portal](https://tigp.sinica.edu.tw) |
| `Top Universities & Labs` | **CSIRO (Australia)** | CSIRO Vacation Scholarships & Research Internships | Asia-Pacific | Primarily Aus/NZ Citizens & Residents (Check PhD Scholarships) | Paid (AUD ~1600/fortnight) | `Seasonal Window` | [Portal](https://www.csiro.au) |
| `Top Universities & Labs` | **University of Oxford & Cambridge** | Summer Research & Turing / Laidlaw Programmes | UK | Varies by Host Lab (Direct PI + College Funding) | Paid / Grant Varies by Dept | `Seasonal Window` | [Portal](https://www.ox.ac.uk) |
| `UN & Top NGOs` | **United Nations (UNDP & UN Women)** | UNDP / UN Women Paid Internship Programmes | Global / Remote | Open Globally (UN Member States Nationals) | Paid (Monthly Living Stipend Adapted to Duty Station) | `Rolling` | [Portal](https://www.undp.org/careers) |
| `UN & Top NGOs` | **UN Secretariat (UN Careers)** | United Nations HQ & Agencies Internship Roster | Global / Remote | Open Globally (Enrolled PG or Final-Yr UG) | Unpaid (Self-Funded / External Grant Needed) | `Rolling` | [Portal](https://careers.un.org) |
| `UN & Top NGOs` | **World Bank Group (WBG)** | WBG Pioneers / Bank Internship Program | North America | Open Globally (Member Country Citizens Eligible) | Paid (Competitive Hourly USD Salary + Travel Allowance) | `Seasonal Window` | [Portal](https://www.worldbank.org/en/about/careers/talent-programs) |
| `UN & Top NGOs` | **International Monetary Fund (IMF)** | IMF Fund Internship Program (FIP) | North America | Open Globally (Member Country Citizens Eligible) | Paid (USD ~7000+/mo + Roundtrip Airfare) | `Open Now` | [Portal](https://www.imf.org/en/About/Recruitment) |
| `UN & Top NGOs` | **World Health Organization (WHO)** | WHO Global Internship Programme (Stellis) | Europe | Open Globally (WHO Member States Nationals) | Paid (Living Allowance if Needing Financial Support + Insurance) | `Rolling` | [Portal](https://www.who.int/careers) |
| `UN & Top NGOs` | **Asian Development Bank (ADB)** | ADB Internship Program | Asia-Pacific | Open to Citizens of ADB Member Countries | Paid (USD Stipend + Return Airfare Contribution) | `Seasonal Window` | [Portal](https://www.adb.org/work-with-us/careers/internship-program) |
| `UN & Top NGOs` | **OECD (Paris)** | OECD Internship Programme | Europe | Open Globally (Visa Support for Paris) | Paid (EUR ~1000/month) | `Rolling` | [Portal](https://www.oecd.org/careers/internship-programme) |
| `UN & Top NGOs` | **World Trade Organization (WTO)** | WTO Young Professionals & Internship Programme | Europe | Citizens of WTO Member States Only | Paid (CHF 60/day + Medical Insurance) | `Rolling` | [Portal](https://www.wto.org/english/thewto_e/vacan_e/iypp_e.htm) |
| `UN & Top NGOs` | **Amnesty International & Human Rights Watch** | Global Human Rights Research & Legal Internships | Global / Remote | Work Authorization or Paid Global Remote Slots Vary | Paid (London/EU Living Wage or Academic Stipend) | `Rolling` | [Portal](https://www.amnesty.org/en/careers) |
| `UN & Top NGOs` | **WWF & Greenpeace International** | Conservation / Climate Policy / Data Internships | Europe | Open by Regional Office Eligibility | Paid (Varies by National Office) | `Rolling` | [Portal](https://wwf.panda.org/jobs_wwf) |
| `UN & Top NGOs` | **Gates Foundation & PATH Global** | Global Health & Development Internships | North America | University Students (Check Country Track) | Paid (USD $28-$45/hr Competitive US Stipend) | `Open Now` | [Portal](https://www.gatesfoundation.org/about/careers) |
| `UN & Top NGOs` | **Doctors Without Borders (MSF)** | MSF HQ Internships (Medical / Logistics / Data) | Europe | Country Work Permit Rules Vary by HQ | Paid (Monthly Living Allowance) | `Rolling` | [Portal](https://www.msf.org/work-msf) |
| `Global Govts & Agencies` | **European Commission** | EU Blue Book Traineeship | Europe | Primarily EU Nationals + Limited Non-EU Quotas | Paid (EUR ~1538/month + Travel Reimbursement) | `Seasonal Window` | [Portal](https://traineeships.ec.europa.eu) |
| `Global Govts & Agencies` | **European Parliament** | Schuman Traineeships | Europe | EU Nationals Primarily + Limited Non-EU Quota | Paid (EUR ~1700+/month) | `Seasonal Window` | [Portal](https://ep-stages.gestmax.eu) |
| `Global Govts & Agencies` | **European Space Agency (ESA)** | ESA Student Internship Programme | Europe | Citizens of ESA Member / Associate / Cooperating States | Paid (Monthly Allowance + Travel Reimbursement) | `Open Now` | [Portal](https://jobs.esa.int) |
| `Global Govts & Agencies` | **NASA (USA)** | NASA International Internship (NASA I2) & OSTEM | North America | OSTEM: US Citizens \| NASA I2: Partner Country Agencies Only | Paid / Country Agency Supported | `Seasonal Window` | [Portal](https://stemgateway.nasa.gov) |
| `Global Govts & Agencies` | **Government of Japan (METI)** | METI Government of Japan International Internship | Asia-Pacific | Open to Developing / Partner Country Students (Very Popular globally) | Fully Funded (JPY Stipend + Roundtrip Flight + Housing) | `Seasonal Window` | [Portal](https://internshipprogram.go.jp/english) |
| `Global Govts & Agencies` | **Alan Turing Institute (UK)** | Turing Enrichment & Data Science Internships | UK | Varies by Visa Route & UK University Enrollment | Paid (Living Grant / Top-Up Bursary) | `Seasonal Window` | [Portal](https://www.turing.ac.uk/work-turing/studentships) |
| `Private Tech & Quant` | **Google** | Google Summer of Code (GSoC) & Global STEP/SWE | Global / Remote | No Visa Needed for GSoC (Global 18+) | Paid (USD 1500-6000 GSoC; USD 40-65/hr US SWE) | `Open Now` | [Portal](https://summerofcode.withgoogle.com) |
| `Private Tech & Quant` | **Linux Foundation** | LFX Mentorship Program | Global / Remote | No Visa Needed (Open Globally) | Paid (USD 3000 - 6600 PPP Adjusted) | `Seasonal Window` | [Portal](https://lfx.linuxfoundation.org/tools/mentorship) |
| `Private Tech & Quant` | **Outreachy** | Outreachy Remote Open-Source Internships | Global / Remote | No Visa Needed (Underrepresented Tech Groups Globally) | Paid (USD 7000 Flat Stipend Worldwide) | `Seasonal Window` | [Portal](https://www.outreachy.org) |
| `Private Tech & Quant` | **Major League Hacking (MLH)** | MLH Fellowship (Software / Production / Web3) | Global / Remote | No Visa Needed (Open Globally) | Paid (Up to USD 5000 Need-Based Stipend) | `Rolling` | [Portal](https://fellowship.mlh.io) |
| `Private Tech & Quant` | **Jane Street** | Quant Trader / Software Engineer Global Internship | North America | Full International Visa Sponsorship Provided | Paid (USD $200k+ Pro-Rated Annual Base + Housing) | `Open Now` | [Portal](https://www.janestreet.com/join-jane-street/internships) |
| `Private Tech & Quant` | **Citadel & IMC Trading** | Quant Research & Trading Global Internships | Global / Remote | Visa Sponsorship Provided Across Hubs | Paid (USD $10000 - $20000/month + Housing) | `Open Now` | [Portal](https://www.citadel.com/careers/students) |
| `Private Tech & Quant` | **Microsoft Global** | Microsoft Explore / Software & Research Internships | Global / Remote | Regional Campus Hiring + Relocation/Visa Support | Paid (Competitive Salary + Relocation Package) | `Open Now` | [Portal](https://careers.microsoft.com/students) |
| `Private Tech & Quant` | **NVIDIA Global** | NVIDIA Deep Learning / Hardware / Robotics Intern | North America | Global Hubs + Visa Support for Top Talent | Paid (USD $45-$65/hr + Housing Support) | `Open Now` | [Portal](https://www.nvidia.com/en-us/about-nvidia/careers/university-recruiting) |
| `Private Tech & Quant` | **McKinsey / BCG / Bain** | Global Summer Business Analyst & Associate Intern | Global / Remote | Country Language Fluency & Local Recruiting Rules Vary | Paid (Top Global Consulting Stipend Rate) | `Open Now` | [Portal](https://www.mckinsey.com/careers/students) |
| `Private Tech & Quant` | **Goldman Sachs Global** | Summer Analyst (Engineering / Investment Banking) | Global / Remote | Regional Work Authorization / Visa Rules Vary by Desk | Paid (Full Pro-Rated Analyst Salary) | `Open Now` | [Portal](https://www.goldmansachs.com/careers/students) |
| `Top Universities & Labs` | **CERN Openlab** | CERN Openlab Summer Student Programme | Europe | Open Globally (All Nationalities Welcome!) | Fully Funded (CHF ~90/day + Travel Support) | `Open Now` | [Portal](https://openlab.cern/education) |
| `Private Tech & Quant` | **Stripe** | Data Analyst, Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://stripe.com/jobs/search?gh_jid=8194287) |
| `Private Tech & Quant` | **Stripe** | Financial Data Analyst Intern, Technical Operations | Asia-Pacific | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://stripe.com/jobs/search?gh_jid=8186442) |
| `Private Tech & Quant` | **Stripe** | High School Internship, Software Engineering (Summer 2027) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://stripe.com/jobs/search?gh_jid=8241260) |
| `Private Tech & Quant` | **Stripe** | Integration Reliability Engineer Intern, Technical Operations | Asia-Pacific | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://stripe.com/jobs/search?gh_jid=8186367) |
| `Private Tech & Quant` | **Stripe** | Master's Machine Learning Engineer, Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://stripe.com/jobs/search?gh_jid=8333074) |
| `Private Tech & Quant` | **Stripe** | PhD Data Scientist, Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://stripe.com/jobs/search?gh_jid=8194285) |
| `Private Tech & Quant` | **Stripe** | PhD Machine Learning Engineer, Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://stripe.com/jobs/search?gh_jid=8328664) |
| `Private Tech & Quant` | **Stripe** | Product Design Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://stripe.com/jobs/search?gh_jid=8332683) |
| `Private Tech & Quant` | **Stripe** | Software Engineer, Intern | Asia-Pacific | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://stripe.com/jobs/search?gh_jid=8130883) |
| `Private Tech & Quant` | **Stripe** | Software Engineer, Intern (Summer) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://stripe.com/jobs/search?gh_jid=8130805) |
| `Private Tech & Quant` | **Stripe** | Software Engineer, Intern (Summer or Winter) | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://stripe.com/jobs/search?gh_jid=8097801) |
| `Private Tech & Quant` | **Databricks** | Data Science Intern (2027 Start) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://databricks.com/company/careers/open-positions/job?gh_jid=6866538002) |
| `Private Tech & Quant` | **Databricks** | PhD GenAI Research Scientist Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://databricks.com/company/careers/open-positions/job?gh_jid=7011263002) |
| `Private Tech & Quant` | **Databricks** | Product Design Intern (2027 Start) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://databricks.com/company/careers/open-positions/job?gh_jid=8787352002) |
| `Private Tech & Quant` | **Databricks** | Product Management Intern (2027) - Amsterdam | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://databricks.com/company/careers/open-positions/job?gh_jid=8133715002) |
| `Private Tech & Quant` | **Databricks** | Product Management Intern (2027) - Belgrade | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://databricks.com/company/careers/open-positions/job?gh_jid=8863328002) |
| `Private Tech & Quant` | **Databricks** | Product Management Intern (2027) - Berlin | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://databricks.com/company/careers/open-positions/job?gh_jid=8145776002) |
| `Private Tech & Quant` | **Databricks** | Product Management Intern (Summer 2027) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://databricks.com/company/careers/open-positions/job?gh_jid=6883068002) |
| `Private Tech & Quant` | **Databricks** | Software Engineering Intern (2027) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://databricks.com/company/careers/open-positions/job?gh_jid=6865687002) |
| `Private Tech & Quant` | **Databricks** | Software Engineering Intern (2027 Start) - Aarhus | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://databricks.com/company/careers/open-positions/job?gh_jid=8133710002) |
| `Private Tech & Quant` | **Databricks** | Software Engineering Intern (2027 Start) - Amsterdam | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://databricks.com/company/careers/open-positions/job?gh_jid=6866534002) |
| `Private Tech & Quant` | **Databricks** | Software Engineering Intern (2027 Start) - Belgrade | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://databricks.com/company/careers/open-positions/job?gh_jid=7640764002) |
| `Private Tech & Quant` | **Databricks** | Software Engineering Intern (2027 Start) - Berlin | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://databricks.com/company/careers/open-positions/job?gh_jid=6866531002) |
| `Private Tech & Quant` | **Databricks** | Software Engineering Intern (2027 Start) - London | UK | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://databricks.com/company/careers/open-positions/job?gh_jid=8847738002) |
| `Private Tech & Quant` | **Figma** | Data Engineer Intern (2027) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/figma/jobs/6178851004?gh_jid=6178851004) |
| `Private Tech & Quant` | **Figma** | PhD Intern, AI Applied Scientist (2027) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/figma/jobs/6207801004?gh_jid=6207801004) |
| `Private Tech & Quant` | **Figma** | PhD Intern, Data Science (2027) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/figma/jobs/6200626004?gh_jid=6200626004) |
| `Private Tech & Quant` | **Figma** | PhD Intern, Security Engineer (2027) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/figma/jobs/6238015004?gh_jid=6238015004) |
| `Private Tech & Quant` | **Figma** | PhD Intern, Software Engineer - Graphics (2027) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/figma/jobs/6219995004?gh_jid=6219995004) |
| `Private Tech & Quant` | **Figma** | PhD Intern, Software Engineer - Interaction Design (2027) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/figma/jobs/6241542004?gh_jid=6241542004) |
| `Private Tech & Quant` | **Figma** | Product Design Intern (2027) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/figma/jobs/6180005004?gh_jid=6180005004) |
| `Private Tech & Quant` | **Figma** | Software Engineer Intern (London, United Kingdom) (Summer 2027) | UK | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/figma/jobs/6152695004?gh_jid=6152695004) |
| `Private Tech & Quant` | **Figma** | Software Engineer Intern (Summer 2027) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/figma/jobs/6143238004?gh_jid=6143238004) |
| `Private Tech & Quant` | **Cloudflare** | People Team Intern, EMEA Employment Compliance & Manager Enablement (Spring 2027) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/cloudflare/jobs/8383449?gh_jid=8383449) |
| `Private Tech & Quant` | **Cloudflare** | Product Manager Intern (2027) - Austin, TX | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/cloudflare/jobs/8274790?gh_jid=8274790) |
| `Private Tech & Quant` | **Cloudflare** | Product Manager Intern (2027) - Lisbon, PT | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/cloudflare/jobs/8332008?gh_jid=8332008) |
| `Private Tech & Quant` | **Cloudflare** | Product Manager Intern (2027) - London, UK | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/cloudflare/jobs/8328914?gh_jid=8328914) |
| `Private Tech & Quant` | **Cloudflare** | Software Engineer Intern (2027) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/cloudflare/jobs/8245197?gh_jid=8245197) |
| `Private Tech & Quant` | **Cloudflare** | Software Engineer Intern (2027) - Austin, TX | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/cloudflare/jobs/8199958?gh_jid=8199958) |
| `Private Tech & Quant` | **Cloudflare** | Software Engineer Intern (2027) - London, UK | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/cloudflare/jobs/8245211?gh_jid=8245211) |
| `Private Tech & Quant` | **Datadog** | Applied Science Intern | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://careers.datadoghq.com/detail/8181440/?gh_jid=8181440) |
| `Private Tech & Quant` | **Datadog** | IT Support Technician Intern | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://careers.datadoghq.com/detail/8129799/?gh_jid=8129799) |
| `Private Tech & Quant` | **Datadog** | Research Science Intern (PhD) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://careers.datadoghq.com/detail/8203657/?gh_jid=8203657) |
| `Private Tech & Quant` | **Datadog** | Software Engineering Intern | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://careers.datadoghq.com/detail/8114186/?gh_jid=8114186) |
| `Private Tech & Quant` | **MongoDB** | 2027 - AI and People Transformation Intern, NYC | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.mongodb.com/careers/job/?gh_jid=8346138) |
| `Private Tech & Quant` | **MongoDB** | 2027 - Finance Intern, San Francisco | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.mongodb.com/careers/job/?gh_jid=8346144) |
| `Private Tech & Quant` | **MongoDB** | 2027 - Software Engineering Intern, AMER | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.mongodb.com/careers/job/?gh_jid=8209134) |
| `Private Tech & Quant` | **MongoDB** | 2027 - Software Engineer Intern, Dublin - 6 Month Internship | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.mongodb.com/careers/job/?gh_jid=8258279) |
| `Private Tech & Quant` | **MongoDB** | 2027 - Summer Software Engineer Intern, Dublin | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.mongodb.com/careers/job/?gh_jid=8267099) |
| `Private Tech & Quant` | **MongoDB** | 2027 - Tax Intern, New York City | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.mongodb.com/careers/job/?gh_jid=8301842) |
| `Private Tech & Quant` | **Coinbase** | Acceleration Programs Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8175363?gh_jid=8175363) |
| `Private Tech & Quant` | **Coinbase** | Accounting Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8173991?gh_jid=8173991) |
| `Private Tech & Quant` | **Coinbase** | Analytics Engineer Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8175471?gh_jid=8175471) |
| `Private Tech & Quant` | **Coinbase** | Associate Product Manager Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8168322?gh_jid=8168322) |
| `Private Tech & Quant` | **Coinbase** | Business Controller Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8175366?gh_jid=8175366) |
| `Private Tech & Quant` | **Coinbase** | Credit Risk Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8175369?gh_jid=8175369) |
| `Private Tech & Quant` | **Coinbase** | Employee and Workplace Experience Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8175429?gh_jid=8175429) |
| `Private Tech & Quant` | **Coinbase** | Forward Deployed Engineer Intern (HR Technology) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8175510?gh_jid=8175510) |
| `Private Tech & Quant` | **Coinbase** | Institutional Operations Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8175569?gh_jid=8175569) |
| `Private Tech & Quant` | **Coinbase** | Internal Audit Analytics Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8221238?gh_jid=8221238) |
| `Private Tech & Quant` | **Coinbase** | Internal Audit Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8175432?gh_jid=8175432) |
| `Private Tech & Quant` | **Coinbase** | Machine Learning Engineer Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8175441?gh_jid=8175441) |
| `Private Tech & Quant` | **Coinbase** | Payment Risk Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8175447?gh_jid=8175447) |
| `Private Tech & Quant` | **Coinbase** | People Analytics Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8175517?gh_jid=8175517) |
| `Private Tech & Quant` | **Coinbase** | Policy Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8175556?gh_jid=8175556) |
| `Private Tech & Quant` | **Coinbase** | Product Design Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8175339?gh_jid=8175339) |
| `Private Tech & Quant` | **Coinbase** | Sales Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8187551?gh_jid=8187551) |
| `Private Tech & Quant` | **Coinbase** | Security Engineer Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8415869?gh_jid=8415869) |
| `Private Tech & Quant` | **Coinbase** | Software Engineer Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8168315?gh_jid=8168315) |
| `Private Tech & Quant` | **Coinbase** | Strategic Sourcing Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8376084?gh_jid=8376084) |
| `Private Tech & Quant` | **Coinbase** | Tax Information Reporting Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8221241?gh_jid=8221241) |
| `Private Tech & Quant` | **Coinbase** | Tax Operations Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8175453?gh_jid=8175453) |
| `Private Tech & Quant` | **Rubrik** | ENG Project/ Program - Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.rubrik.com/company/careers/departments/job.8166514?gh_jid=8166514) |
| `Private Tech & Quant` | **Rubrik** | Payroll Industrial Trainee | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.rubrik.com/company/careers/departments/job.8305308?gh_jid=8305308) |
| `Private Tech & Quant` | **Rubrik** | Product Growth Intern (MBA), Summer 2027 | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.rubrik.com/company/careers/departments/job.8224424?gh_jid=8224424) |
| `Private Tech & Quant` | **Rubrik** | Product Management Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.rubrik.com/company/careers/departments/job.8345283?gh_jid=8345283) |
| `Private Tech & Quant` | **Rubrik** | Product Management Intern (MSP), Summer 2027 | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.rubrik.com/company/careers/departments/job.8346967?gh_jid=8346967) |
| `Private Tech & Quant` | **Rubrik** | Product Management Intern (MSP), Winter 2027 | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.rubrik.com/company/careers/departments/job.8412766?gh_jid=8412766) |
| `Private Tech & Quant` | **Rubrik** | Product Management Intern (RCV), Summer 2027 | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.rubrik.com/company/careers/departments/job.8350601?gh_jid=8350601) |
| `Private Tech & Quant` | **Rubrik** | Sales Engineering Intern (London), Summer 2027 | UK | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.rubrik.com/company/careers/departments/job.8351223?gh_jid=8351223) |
| `Private Tech & Quant` | **Rubrik** | Sales Engineering Intern, Summer 2027 | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.rubrik.com/company/careers/departments/job.8268237?gh_jid=8268237) |
| `Private Tech & Quant` | **Rubrik** | Software Engineer (CPD) - Winter Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.rubrik.com/company/careers/departments/job.8166537?gh_jid=8166537) |
| `Private Tech & Quant` | **Rubrik** | Software Engineer (UI) - Winter Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.rubrik.com/company/careers/departments/job.8413157?gh_jid=8413157) |
| `Private Tech & Quant` | **Notion** | Software Engineer Intern (Summer 2027) | North America | No Visa Needed (Remote) | Paid (Company Standard) | `Rolling` | [Portal](https://jobs.ashbyhq.com/notion/3fba1c39-c5cb-47d7-9ad2-1cec4d7e9d0c) |
| `Private Tech & Quant` | **Notion** | Software Engineer Intern, Mobile (Winter 2027) | North America | No Visa Needed (Remote) | Paid (Company Standard) | `Rolling` | [Portal](https://jobs.ashbyhq.com/notion/2b587e66-deac-421a-a824-9415ba78b5a7) |
| `Private Tech & Quant` | **Notion** | Software Engineering Intern, Frontend (Summer 2027) | North America | No Visa Needed (Remote) | Paid (Company Standard) | `Rolling` | [Portal](https://jobs.ashbyhq.com/notion/43ffba97-b64a-4c6a-ac13-c803253c9413) |
| `Private Tech & Quant` | **Notion** | Software Engineering Intern, iOS (Summer 2027) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://jobs.ashbyhq.com/notion/27090d0f-07d3-419b-adaa-837b5e22f947) |
| `Private Tech & Quant` | **Notion** | Product Design Intern (Summer 2027) | North America | No Visa Needed (Remote) | Paid (Company Standard) | `Rolling` | [Portal](https://jobs.ashbyhq.com/notion/ea6f01b1-dda2-4b0f-b351-d3e7c5e9c9e9) |
| `Private Tech & Quant` | **Perplexity** | Internship - Search Machine Learning Engineer | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://jobs.ashbyhq.com/Perplexity/9246cf02-26fd-4ae8-90c5-639c6e85e9e2) |
| `Private Tech & Quant` | **Perplexity** | Internship - Search Backend Infra Engineer | Global / Remote | No Visa Needed (Remote) | Paid (Company Standard) | `Rolling` | [Portal](https://jobs.ashbyhq.com/Perplexity/be94e89b-89d5-4f2a-a58b-7929c8d97f92) |
<!-- LIVE_TABLE:END -->
