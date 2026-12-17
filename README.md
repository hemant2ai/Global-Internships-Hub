# Global Internships Hub — Universities, UN/NGOs, Govts & Live Tech

![Global Internships Hub Banner](assets/global_banner.svg)

<div align="center">

[![Open Live Web Portal](https://img.shields.io/badge/LAUNCH%20INTERACTIVE%20WEB%20PORTAL-Live%20Dashboard-0284c7?style=for-the-badge&logo=googlechrome&logoColor=white)](https://hemant2ai.github.io/Global-Internships-Hub/)
[![Top Universities & Labs](https://img.shields.io/badge/50%2B%20Universities%20%26%20Labs-Filter-38bdf8?style=for-the-badge)](https://hemant2ai.github.io/Global-Internships-Hub/?chip=uni)
[![Fully Funded Only](https://img.shields.io/badge/Fully%20Funded-Flights%20%2B%20Housing-22c55e?style=for-the-badge)](https://hemant2ai.github.io/Global-Internships-Hub/?chip=funded)
[![Open Globally](https://img.shields.io/badge/Visa%20Safe-Open%20Globally-a855f7?style=for-the-badge)](https://hemant2ai.github.io/Global-Internships-Hub/?visa=global)

> **Interactive Web Portal:** **[https://hemant2ai.github.io/Global-Internships-Hub/](https://hemant2ai.github.io/Global-Internships-Hub/)** (auto-deployed via GitHub Pages) • **Local launch:** double-click `start_portal.bat`
>
> **Portal Features:** Global Eligibility Matcher (`UG` / `Masters` / `PhD` / `Visa` / `No-IELTS`) • **Side-by-Side Compare Modal** (Stipend vs Housing vs Airfare) • **1-Effort Bundles** (`Amgen`, `Zero-IELTS EU`, `Cold-PI`) • **Multi-Stage & LOR Tracker + JSON Backup** • **GPA/Bavarian Grade Converter** • **Professor Cold-Email Builder**

</div>

An **auto-updating international internships & research fellowships hub** spanning **Top Global Universities** (CERN, ETH Zurich, EPFL, Mitacs Canada, OIST Japan, Max Planck, Caltech, Amgen Scholars, UTokyo, NUS/NTU, Oxford/Cambridge), **UN & Top NGOs** (UNDP, UN Women, World Bank, IMF, WHO, ADB, OECD, WTO, Wikimedia, Mozilla, CZI, Amnesty, HRW, WWF, MSF), **Global Governments** (EU Blue Book, European Parliament Schuman, ESA Space, NASA I², METI Japan, Alan Turing Institute UK), and **Private Tech / Quant / Frontier AI** (`Global_Internships.csv` + live ATS boards synced every 6 hours).

<!-- LIVE_STATS:START -->
_Last auto-sync: `2026-12-17T21:48:42Z` • **171 Global Opportunities** • **31 Fully Funded (Flights+Housing)** • **170 Paid**_
<!-- LIVE_STATS:END -->

---

## Coverage by Institutional Pillar

<!-- CATEGORY_BREAKDOWN:START -->
| Category | Count | Key Institutions |
|---|---:|---|
| **Top Universities & Labs** | 50 | CERN, ETH Zurich, EPFL, INSAIT, CISPA, Aalto, DESY, INRIA, Max Planck, ISTA, CMU RISS, Caltech, WHOI, LPI, Mitacs, KAUST, MBZUAI, OIST, NII, UTokyo, Kyoto, A*STAR SIPGA, NUS/NTU, CUHK/HKUST/HKU, Westlake, Tsinghua, Amgen Scholars |
| **UN & Top NGOs** | 14 | UNDP, UN Women, World Bank, IMF, WHO, ADB, OECD, WTO, Amnesty, HRW, WWF, Gates Foundation, MSF |
| **Global Govts & Agencies** | 6 | EU Blue Book, European Parliament Schuman, ESA Space, NASA I², METI Japan, Alan Turing Institute UK |
| **Private Tech & Quant** | 101 | Google, Microsoft, NVIDIA, Jane Street, Citadel, McKinsey/BCG, Goldman, GSoC/LFX/Outreachy + Live ATS Feeds |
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
| `Top Universities & Labs` | **CERN Openlab** | CERN Openlab Summer Student Programme | Europe | Open Globally (All Nationalities Welcome) | Fully Funded (CHF ~90/day + Travel Support) | `Open Now` | [Portal](https://openlab.cern/education) |
| `Top Universities & Labs` | **ETH Zurich** | Student Summer Research Fellowship (CS) | Europe | Open Globally (Visa Support Provided) | Fully Funded (CHF ~4000 Total + Travel + Visa) | `Open Now` | [Portal](https://inf.ethz.ch/studies/summer-research-fellowship.html) |
| `Top Universities & Labs` | **EPFL** | Summer@EPFL & Life Sciences SSRP | Europe | Open Globally (All Nationalities Eligible) | Fully Funded (CHF 1700/mo + Housing + Flight) | `Open Now` | [Portal](https://summer.epfl.ch) |
| `Top Universities & Labs` | **INSAIT (Sofia University)** | INSAIT SURF Summer Research Fellowship | Europe | Open Globally (Visa Arranged) | Fully Funded (EUR 1500/mo + Housing + Travel + Visa) | `Open Now` | [Portal](https://insait.ai) |
| `Top Universities & Labs` | **CISPA Helmholtz Center** | CISPA Summer Research Internship (CSR) | Europe | Open Globally (Visa Coordination Included) | Paid (EUR ~2500+/mo German Public Research Scale) | `Open Now` | [Portal](https://cispa.de) |
| `Top Universities & Labs` | **Aalto University (AScI)** | Aalto Science Institute International Summer Research | Europe | Open Globally (Visa / Residence Support) | Paid (EUR 2000+/mo + Travel Bonus EUR 400-800) | `Seasonal Window` | [Portal](https://www.aalto.fi/en/aalto-science-institute-asci) |
| `Top Universities & Labs` | **DESY (Germany)** | DESY Summer Student Programme | Europe | Open Globally (All Nationalities Eligible) | Fully Funded (Daily Allowance + Travel + Housing Help) | `Open Now` | [Portal](https://summerstudents.desy.de) |
| `Top Universities & Labs` | **INRIA France** | INRIA International Research Internships | Europe | Open Globally (Hosting Convention Provided) | Paid (French Statutory Stipend + Subsidized Meals) | `Rolling` | [Portal](https://www.inria.fr/en) |
| `Top Universities & Labs` | **Max Planck Institutes** | Max Planck Summer Internships (MPI-SWS / IS / INF) | Europe | Open Globally (All Nationalities) | Fully Funded (Monthly Stipend + Housing + Travel) | `Seasonal Window` | [Portal](https://www.mpg.de/en) |
| `Top Universities & Labs` | **ISTA (Austria)** | ISTA Scientific Research Internships | Europe | Open Globally (Residence Support) | Paid (EUR ~1150+/month Monthly Salary) | `Rolling` | [Portal](https://phd.ista.ac.at) |
| `Top Universities & Labs` | **DAAD Germany** | DAAD RISE Germany & RISE Worldwide | Europe | RISE Germany: US / Canada / UK / Ireland Enrolled Only | Fully Funded (EUR ~934/mo + Health + Travel) | `Open Now` | [Portal](https://www.daad.de/rise/en/rise-germany) |
| `Top Universities & Labs` | **KTH Royal Institute (Sweden)** | KTH Visiting & Summer Research Projects | Europe | Open Globally (Direct PI Match / Exchange) | Varies (Dept Grant / Erasmus / Self-Funded) | `Open Now` | [Portal](https://www.kth.se) |
| `Top Universities & Labs` | **TU Delft (Netherlands)** | TU Delft Aerospace / CS / Engineering Research | Europe | Open to EU & Partner Non-EU University Agreements | Varies by Faculty / QuTech Grant | `Open Now` | [Portal](https://www.tudelft.nl) |
| `Top Universities & Labs` | **University of Oxford & Cambridge** | Oxford / Cambridge Visiting & Amgen / Laidlaw Research | UK | Amgen Cambridge Open to EU/UK; Dept Labs Open Globally With Grant | Fully Funded (Amgen Cambridge) / Dept Grants Vary | `Open Now` | [Portal](https://www.ox.ac.uk) |
| `Top Universities & Labs` | **Imperial College London & UCL** | UROP & Departmental Summer Research Internships | UK | Enrolled UK/EU Students & Direct Sponsored Visitors | Paid (Weekly Bursary GBP ~350-450/wk When Funded) | `Seasonal Window` | [Portal](https://www.imperial.ac.uk) |
| `Top Universities & Labs` | **University of Edinburgh** | Informatics & AI Summer Research Internships | UK | Open to International Applicants With Visa / Grant Route | Varies by Lab / EPSRC / UKRI Grant | `Seasonal Window` | [Portal](https://www.ed.ac.uk) |
| `Top Universities & Labs` | **Mitacs (Canada)** | Mitacs Globalink Research Internship (GRI) | North America | Open to Partner Countries (India / Brazil / Mexico / UK / EU) | Fully Funded (Airfare + Stipend + Housing Support) | `Seasonal Window` | [Portal](https://www.mitacs.ca) |
| `Top Universities & Labs` | **Carnegie Mellon University (CMU)** | CMU RISS (Robotics Institute Summer Scholars) | North America | Open Globally (International UG Welcome + J-1 Support) | Fully Funded / Scholarship Supported (Stipend + Travel Options) | `Open Now` | [Portal](https://riss.ri.cmu.edu) |
| `Top Universities & Labs` | **Caltech** | SURF & WAVE Research Fellowships | North America | Campus Projects Open Globally (J-1 Visa); JPL US Only | Fully Funded (USD 7400 - 7740 Total) | `Open Now` | [Portal](https://sfp.caltech.edu) |
| `Top Universities & Labs` | **WHOI (Woods Hole Oceanographic)** | WHOI Summer Student Fellowship | North America | Open Globally (All Nationalities Eligible + J-1) | Fully Funded (USD ~721/week + Housing + Roundtrip Airfare) | `Open Now` | [Portal](https://www.whoi.edu/what-we-do/educate/undergraduate/summer-student-fellowship) |
| `Top Universities & Labs` | **Lunar and Planetary Institute (LPI)** | LPI Summer Intern Program in Planetary Science | North America | Open Globally (International UG Eligible With Visa) | Fully Funded (USD $13000+ Stipend/Living + Travel) | `Open Now` | [Portal](https://www.lpi.usra.edu/lpiintern) |
| `Top Universities & Labs` | **Harvard University** | Harvard PRISE / Herchel Smith / Amgen Scholars | North America | Amgen & Dept Fellows Vary (Check International Eligibility) | Fully Funded (Housing + Meals + Stipend) | `Open Now` | [Portal](https://seo.harvard.edu) |
| `Top Universities & Labs` | **Stanford University** | Stanford Amgen Scholars / CSLI / SURGE | North America | Stanford Amgen Open to Non-US Studying Abroad & US Students | Fully Funded (Amgen: Stipend + Housing + Travel + Symposium) | `Open Now` | [Portal](https://amgenscholars.stanford.edu) |
| `Top Universities & Labs` | **MIT** | MIT MSRP / Global Diversity Lab / CSAIL Visiting | North America | MSRP: US/PR Primarily \| CSAIL & GDL Open via PI/Partners | Paid (MSRP Fully Funded; Lab Visitors Vary) | `Open Now` | [Portal](https://oge.mit.edu/msrp) |
| `Top Universities & Labs` | **Princeton University** | Princeton MolBio SURP / PPPL Plasma Internships | North America | Departmental Tracks Vary (Check Visa Sponsorship Route) | Paid (USD $5000+ Stipend + Housing Options) | `Open Now` | [Portal](https://molbio.princeton.edu) |
| `Top Universities & Labs` | **UCLA** | UCLA Amgen Scholars & CARE Research Programs | North America | UCLA Amgen Open Globally to 4-Year UG Students | Fully Funded (Stipend + Housing + Food + Travel) | `Open Now` | [Portal](https://bioscience.ucla.edu) |
| `Top Universities & Labs` | **UC Berkeley** | SUPERB / Amgen Scholars / Berkeley Lab | North America | Amgen Accepts International Students; SUPERB NSF US Only | Fully Funded (Amgen Track Includes Housing & Airfare) | `Open Now` | [Portal](https://amgenscholars.com) |
| `Top Universities & Labs` | **University of Toronto & UWaterloo** | UofT Summer Research / Vector Institute / Waterloo | North America | Open Globally via Partner Exchange / Mitacs Globalink | Paid via Mitacs / Dept Fellowships (CAD 6000+) | `Open Now` | [Portal](https://www.utoronto.ca) |
| `Top Universities & Labs` | **KAUST (Saudi Arabia)** | KAUST Visiting Student Research Program (VSRP) | Global / Remote | Open Globally (Full Visa & Flight Support) | Fully Funded (USD 1000/mo + Private Housing + Flight + Visa) | `Rolling` | [Portal](https://vsrp.kaust.edu.sa) |
| `Top Universities & Labs` | **MBZUAI (UAE)** | MBZUAI Undergraduate Research Internship (UGRIP) | Global / Remote | Open Globally (Visa & Relocation Covered) | Fully Funded (Generous Monthly Stipend + Housing + Travel) | `Seasonal Window` | [Portal](https://mbzuai.ac.ae) |
| `Top Universities & Labs` | **NYU Abu Dhabi** | NYUAD Visiting Student & Summer Research | Global / Remote | Open Globally (UAE Research Permit Covered) | Paid / Housing & Travel Grants Provided | `Open Now` | [Portal](https://nyuad.nyu.edu) |
| `Top Universities & Labs` | **Weizmann Institute of Science** | Kupcinet-Getz International Summer Science School | Europe | Open Globally (All Nationalities Eligible) | Fully Funded (Weekly Stipend + Free Dorms + Roundtrip Flight) | `Open Now` | [Portal](https://www.weizmann.ac.il) |
| `Top Universities & Labs` | **OIST (Japan)** | OIST Research Internship Programme | Asia-Pacific | Open Globally (Visa & Flight Arranged) | Fully Funded (JPY 2400/day + Free Apartment + Flight) | `Seasonal Window` | [Portal](https://www.oist.jp/admissions/research-internships) |
| `Top Universities & Labs` | **NII (National Inst. of Informatics Japan)** | NII International Internship Program | Asia-Pacific | Requires Active Home University MOU With NII | Fully Funded (JPY ~171000/mo Living Allowance) | `Seasonal Window` | [Portal](https://www.nii.ac.jp/en/about/international/mouresearch) |
| `Top Universities & Labs` | **University of Tokyo** | UTRIP & UTokyo Amgen Scholars Program | Asia-Pacific | Open Globally (Enrolled Outside Japan) | Fully Funded (JPY Stipend + Flight + Housing) | `Open Now` | [Portal](https://www.s.u-tokyo.ac.jp/en/utrip) |
| `Top Universities & Labs` | **Kyoto University** | Kyoto University Amgen Scholars & Research Track | Asia-Pacific | Open to Asian & Global Colleges (Check Track Rules) | Fully Funded (Stipend + Housing + Airfare) | `Open Now` | [Portal](https://www.kyoto-u.ac.jp) |
| `Top Universities & Labs` | **NIMS (Japan)** | NIMS Internship Program | Asia-Pacific | Open Globally (Visa Support Provided) | Fully Funded (JPY ~2760/day + Free Guest House) | `Seasonal Window` | [Portal](https://www.nims.go.jp/eng/) |
| `Top Universities & Labs` | **A*STAR (Singapore)** | A*STAR SIPGA (Pre-Graduate Award) | Asia-Pacific | Open Globally (Visa Arranged by A*STAR) | Paid (SGD ~2000/month + Airfare Grant + Insurance) | `Rolling` | [Portal](https://www.a-star.edu.sg/Scholarships) |
| `Top Universities & Labs` | **NUS (Singapore)** | NUS Computing Workshop / Direct PI & SERIUS | Asia-Pacific | SERIUS: US/CA Only \| NUS SoC & PI Labs Open Globally | Paid (SGD 1500+/mo or Housing Subsidy) | `Open Now` | [Portal](https://www.nus.edu.sg) |
| `Top Universities & Labs` | **NTU (Singapore)** | NTU India Connect & Global Research Programme | Asia-Pacific | India Connect: Indian Univs \| NTU Research Open Globally | Paid (SGD Stipend + Housing Grant + Airfare Partial) | `Open Now` | [Portal](https://www.ntu.edu.sg) |
| `Top Universities & Labs` | **CUHK (Hong Kong)** | CUHK SURP (Summer Undergraduate Research Programme) | Asia-Pacific | Open Globally (Overseas UG Outside Hong Kong) | Paid / Housing Guaranteed On Campus | `Open Now` | [Portal](https://www.summer.cuhk.edu.hk/surp) |
| `Top Universities & Labs` | **HKUST (Hong Kong)** | HKUST IVISP (International Visiting Internship) | Asia-Pacific | Open Globally (Non-Local Bachelor's/Master's + Visa) | Paid (HK$ 10000 - 12000/month Allowance Options) | `Open Now` | [Portal](https://pg.hkust.edu.hk) |
| `Top Universities & Labs` | **HKU (University of Hong Kong)** | HKU Summer Research Programme | Asia-Pacific | Open Globally (Undergraduate Students Outside HK) | Paid (Fellowship Up to HK$ 10000 + Housing Aid) | `Open Now` | [Portal](https://www.hku.hk) |
| `Top Universities & Labs` | **Academia Sinica & NTHU (Taiwan)** | TIGP-IIP (International Internship Program) | Asia-Pacific | Open Globally (English Taught) | Fully Funded (NTD 30000/mo + Roundtrip Airfare) | `Seasonal Window` | [Portal](https://tigp.sinica.edu.tw) |
| `Top Universities & Labs` | **Westlake University (China)** | Westlake Summer Research Internship | Asia-Pacific | Open Globally (Visa Support Provided) | Paid (Free On-Campus Housing + ~1760 RMB Living Allowance) | `Seasonal Window` | [Portal](https://en.westlake.edu.cn) |
| `Top Universities & Labs` | **Tsinghua University** | Tsinghua Amgen Scholars & Global Research | Asia-Pacific | Open Globally to Students Outside Mainland China | Fully Funded (Amgen Covers Flight/Housing/Stipend) | `Seasonal Window` | [Portal](https://tsinghuaamgenscholars.com) |
| `Top Universities & Labs` | **KAIST & SNU (South Korea)** | KAIST Global Summer Research / GKS Fellowship | Asia-Pacific | Open Globally (ASEAN / India / Global Programs) | Paid (KRW Living Allowance + Housing Varies) | `Seasonal Window` | [Portal](https://www.kaist.ac.kr) |
| `Top Universities & Labs` | **CSIRO (Australia)** | CSIRO Vacation Scholarships & Data61 Internships | Asia-Pacific | Primarily Aus / NZ Citizens & Residents (PhD Open Globally) | Paid (AUD ~1600/fortnight) | `Seasonal Window` | [Portal](https://www.csiro.au) |
| `Top Universities & Labs` | **Amgen Scholars Program** | Amgen Scholars Global (US / Europe / Asia Hosts) | Global / Remote | Regional Eligibility Quotas (US Track / EU Track / Asia Track) | Fully Funded (Stipend + Housing + Flights + Symposium) | `Open Now` | [Portal](https://amgenscholars.com) |
| `UN & Top NGOs` | **United Nations (UNDP & UN Women)** | UNDP / UN Women Paid Internship Programmes | Global / Remote | Open Globally (UN Member States Nationals) | Paid (Monthly Living Stipend Adapted to Duty Station) | `Rolling` | [Portal](https://www.undp.org/careers) |
| `UN & Top NGOs` | **UN Secretariat (UN Careers)** | United Nations HQ & Agencies Internship Roster | Global / Remote | Open Globally (Enrolled PG or Final-Yr UG) | Unpaid (Self-Funded / External Grant Needed) | `Rolling` | [Portal](https://careers.un.org) |
| `UN & Top NGOs` | **World Bank Group (WBG)** | WBG Pioneers / Bank Internship Program | North America | Open Globally (Member Country Citizens Eligible) | Paid (Competitive Hourly USD Salary + Travel Allowance) | `Open Now` | [Portal](https://www.worldbank.org/en/about/careers) |
| `UN & Top NGOs` | **International Monetary Fund (IMF)** | IMF Fund Internship Program (FIP) | North America | Open Globally (Member Country Citizens Eligible) | Paid (USD ~7000+/mo + Roundtrip Airfare) | `Open Now` | [Portal](https://www.imf.org/external/np/adm/rec/recruit.htm) |
| `UN & Top NGOs` | **World Health Organization (WHO)** | WHO Global Internship Programme (Stellis) | Europe | Open Globally (WHO Member States Nationals) | Paid (Living Allowance if Needing Financial Support + Insurance) | `Rolling` | [Portal](https://www.who.int/careers) |
| `UN & Top NGOs` | **Asian Development Bank (ADB)** | ADB Internship Program | Asia-Pacific | Open to Citizens of ADB Member Countries | Paid (USD Stipend + Return Airfare Contribution) | `Open Now` | [Portal](https://www.adb.org/work-with-us/careers/internship-program) |
| `UN & Top NGOs` | **OECD (Paris)** | OECD Internship Programme | Europe | Open Globally (Visa Support for Paris) | Paid (EUR ~1000/month) | `Rolling` | [Portal](https://www.oecd.org/careers/internship-programme) |
| `UN & Top NGOs` | **World Trade Organization (WTO)** | WTO Young Professionals & Internship Programme | Europe | Citizens of WTO Member States Only | Paid (CHF 60/day + Medical Insurance) | `Rolling` | [Portal](https://www.wto.org/english/thewto_e/vacan_e/iypp_e.htm) |
| `UN & Top NGOs` | **Amnesty International & Human Rights Watch** | Global Human Rights Research & Legal Internships | Global / Remote | Work Authorization or Paid Global Remote Slots Vary | Paid (London/EU Living Wage or Academic Stipend) | `Rolling` | [Portal](https://www.amnesty.org/en/careers) |
| `UN & Top NGOs` | **WWF & Greenpeace International** | Conservation / Climate Policy / Data Internships | Europe | Open by Regional Office Eligibility | Paid (Varies by National Office) | `Rolling` | [Portal](https://wwf.panda.org/jobs_wwf) |
| `UN & Top NGOs` | **Gates Foundation & PATH Global** | Global Health & Development Internships | North America | University Students (Check Country Track) | Paid (USD $28-$45/hr Competitive US Stipend) | `Seasonal Window` | [Portal](https://www.gatesfoundation.org/about/careers) |
| `UN & Top NGOs` | **Doctors Without Borders (MSF)** | MSF HQ Internships (Medical / Logistics / Data) | Europe | Country Work Permit Rules Vary by HQ | Paid (Monthly Living Allowance) | `Rolling` | [Portal](https://www.msf.org/work-msf) |
| `Global Govts & Agencies` | **European Commission** | EU Blue Book Traineeship | Europe | Primarily EU Nationals + Limited Non-EU Quotas | Paid (EUR ~1538/month + Travel Reimbursement) | `Seasonal Window` | [Portal](https://traineeships.ec.europa.eu) |
| `Global Govts & Agencies` | **European Parliament** | Schuman Traineeships | Europe | EU Nationals Primarily + Limited Non-EU Quota | Paid (EUR ~1700+/month) | `Seasonal Window` | [Portal](https://ep-stages.gestmax.eu) |
| `Global Govts & Agencies` | **European Space Agency (ESA)** | ESA Student Internship Programme | Europe | Citizens of ESA Member / Associate / Cooperating States | Paid (Monthly Allowance + Travel Reimbursement) | `Open Now` | [Portal](https://jobs.esa.int) |
| `Global Govts & Agencies` | **NASA (USA)** | NASA International Internship (NASA I2) & OSTEM | North America | OSTEM: US Citizens \| NASA I2: Partner Country Agencies Only | Paid / Country Agency Supported | `Seasonal Window` | [Portal](https://stemgateway.nasa.gov) |
| `Global Govts & Agencies` | **Government of Japan (METI)** | METI Government of Japan International Internship | Asia-Pacific | Open to Developing / Partner Country Students Globally | Fully Funded (JPY Stipend + Roundtrip Flight + Housing) | `Seasonal Window` | [Portal](https://internshipprogram.go.jp/english) |
| `Global Govts & Agencies` | **Alan Turing Institute (UK)** | Turing Enrichment & Data Science Internships | UK | Varies by Visa Route & UK University Enrollment | Paid (Living Grant / Top-Up Bursary) | `Seasonal Window` | [Portal](https://www.turing.ac.uk/work-turing/studentships) |
| `Private Tech & Quant` | **Google** | Google Summer of Code (GSoC) & Global STEP/SWE | Global / Remote | No Visa Needed for GSoC (Global 18+) | Paid (USD 1500-6000 GSoC; USD 40-65/hr US SWE) | `Seasonal Window` | [Portal](https://summerofcode.withgoogle.com) |
| `Private Tech & Quant` | **Linux Foundation** | LFX Mentorship Program | Global / Remote | No Visa Needed (Open Globally) | Paid (USD 3000 - 6600 PPP Adjusted) | `Seasonal Window` | [Portal](https://lfx.linuxfoundation.org/tools/mentorship) |
| `Private Tech & Quant` | **Outreachy** | Outreachy Remote Open-Source Internships | Global / Remote | No Visa Needed (Underrepresented Tech Groups Globally) | Paid (USD 7000 Flat Stipend Worldwide) | `Seasonal Window` | [Portal](https://www.outreachy.org) |
| `Private Tech & Quant` | **Major League Hacking (MLH)** | MLH Fellowship (Software / Production / Web3) | Global / Remote | No Visa Needed (Open Globally) | Paid (Up to USD 5000 Need-Based Stipend) | `Rolling` | [Portal](https://fellowship.mlh.io) |
| `Private Tech & Quant` | **Jane Street** | Quant Trader / Software Engineer Global Internship | North America | Full International Visa Sponsorship Provided | Paid (USD $200k+ Pro-Rated Annual Base + Housing) | `Seasonal Window` | [Portal](https://www.janestreet.com/join-jane-street/internships) |
| `Private Tech & Quant` | **Citadel & IMC Trading** | Quant Research & Trading Global Internships | Global / Remote | Visa Sponsorship Provided Across Hubs | Paid (USD $10000 - $20000/month + Housing) | `Seasonal Window` | [Portal](https://www.citadel.com/careers/students) |
| `Private Tech & Quant` | **Microsoft Global** | Microsoft Explore / Software & Research Internships | Global / Remote | Regional Campus Hiring + Relocation / Visa Support | Paid (Competitive Salary + Relocation Package) | `Seasonal Window` | [Portal](https://careers.microsoft.com/students) |
| `Private Tech & Quant` | **NVIDIA Global** | NVIDIA Deep Learning / Hardware / Robotics Intern | North America | Global Hubs + Visa Support for Top Talent | Paid (USD $45-$65/hr + Housing Support) | `Open Now` | [Portal](https://www.nvidia.com/en-us/about-nvidia/careers/university-recruiting) |
| `Private Tech & Quant` | **McKinsey / BCG / Bain** | Global Summer Business Analyst & Associate Intern | Global / Remote | Country Language Fluency & Local Recruiting Rules Vary | Paid (Top Global Consulting Stipend Rate) | `Seasonal Window` | [Portal](https://www.mckinsey.com/careers/students) |
| `Private Tech & Quant` | **Goldman Sachs Global** | Summer Analyst (Engineering / Investment Banking) | Global / Remote | Regional Work Authorization / Visa Rules Vary by Desk | Paid (Full Pro-Rated Analyst Salary) | `Seasonal Window` | [Portal](https://www.goldmansachs.com/careers/students) |
| `Private Tech & Quant` | **Stripe** | Data Analyst, Intern | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://stripe.com/jobs/search?gh_jid=8194291) |
| `Private Tech & Quant` | **Stripe** | Finance & Strategy Intern | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://stripe.com/jobs/search?gh_jid=8496305) |
| `Private Tech & Quant` | **Stripe** | Financial Data Analyst Intern, Technical Operations | Asia-Pacific | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://stripe.com/jobs/search?gh_jid=8186442) |
| `Private Tech & Quant` | **Stripe** | High School Internship, Software Engineering (Summer 2027) | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://stripe.com/jobs/search?gh_jid=8241260) |
| `Private Tech & Quant` | **Stripe** | Master's Machine Learning Engineer, Intern | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://stripe.com/jobs/search?gh_jid=8333074) |
| `Private Tech & Quant` | **Stripe** | PhD Data Scientist, Intern | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://stripe.com/jobs/search?gh_jid=8194283) |
| `Private Tech & Quant` | **Stripe** | PhD Machine Learning Engineer, Intern | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://stripe.com/jobs/search?gh_jid=8328662) |
| `Private Tech & Quant` | **Stripe** | Product Design Intern | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://stripe.com/jobs/search?gh_jid=8332681) |
| `Private Tech & Quant` | **Stripe** | Software Engineer, Intern | Asia-Pacific | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://stripe.com/jobs/search?gh_jid=8130883) |
| `Private Tech & Quant` | **Stripe** | Software Engineer, Intern (Summer) | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://stripe.com/jobs/search?gh_jid=8128745) |
| `Private Tech & Quant` | **Stripe** | Software Engineer, Intern (Summer or Winter) | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://stripe.com/jobs/search?gh_jid=8097801) |
| `Private Tech & Quant` | **Databricks** | Data Science Intern (2027 Start) | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://databricks.com/company/careers/open-positions/job?gh_jid=6866538002) |
| `Private Tech & Quant` | **Databricks** | PhD GenAI Research Scientist Intern | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://databricks.com/company/careers/open-positions/job?gh_jid=7011263002) |
| `Private Tech & Quant` | **Databricks** | Product Design Intern (2027 Start) | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://databricks.com/company/careers/open-positions/job?gh_jid=8787352002) |
| `Private Tech & Quant` | **Databricks** | Product Management Intern (2027) - Amsterdam | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://databricks.com/company/careers/open-positions/job?gh_jid=8133715002) |
| `Private Tech & Quant` | **Databricks** | Product Management Intern (2027) - Belgrade | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://databricks.com/company/careers/open-positions/job?gh_jid=8863328002) |
| `Private Tech & Quant` | **Databricks** | Product Management Intern (2027) - Berlin | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://databricks.com/company/careers/open-positions/job?gh_jid=8145776002) |
| `Private Tech & Quant` | **Databricks** | Software Engineering Intern (2027) | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://databricks.com/company/careers/open-positions/job?gh_jid=6865687002) |
| `Private Tech & Quant` | **Databricks** | Software Engineering Intern (2027 Start) - Aarhus | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://databricks.com/company/careers/open-positions/job?gh_jid=8133710002) |
| `Private Tech & Quant` | **Databricks** | Software Engineering Intern (2027 Start) - Amsterdam | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://databricks.com/company/careers/open-positions/job?gh_jid=6866534002) |
| `Private Tech & Quant` | **Databricks** | Software Engineering Intern (2027 Start) - Belgrade | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://databricks.com/company/careers/open-positions/job?gh_jid=7640764002) |
| `Private Tech & Quant` | **Databricks** | Software Engineering Intern (2027 Start) - Berlin | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://databricks.com/company/careers/open-positions/job?gh_jid=6866531002) |
| `Private Tech & Quant` | **Databricks** | Software Engineering Intern (2027 Start) - London | UK | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://databricks.com/company/careers/open-positions/job?gh_jid=8847738002) |
| `Private Tech & Quant` | **Figma** | PhD Intern, AI Applied Scientist (2027) | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/figma/jobs/6207801004?gh_jid=6207801004) |
| `Private Tech & Quant` | **Figma** | PhD Intern, Data Science (2027) | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/figma/jobs/6200626004?gh_jid=6200626004) |
| `Private Tech & Quant` | **Figma** | PhD Intern, Security Engineer (2027) | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/figma/jobs/6238015004?gh_jid=6238015004) |
| `Private Tech & Quant` | **Figma** | PhD Intern, Software Engineer - Interaction Design (2027) | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/figma/jobs/6241542004?gh_jid=6241542004) |
| `Private Tech & Quant` | **Figma** | Product Design Intern (2027) | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/figma/jobs/6180005004?gh_jid=6180005004) |
| `Private Tech & Quant` | **Figma** | Software Engineer Intern (London, United Kingdom) (Summer 2027) | UK | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/figma/jobs/6152695004?gh_jid=6152695004) |
| `Private Tech & Quant` | **Figma** | Software Engineer Intern (Summer 2027) | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/figma/jobs/6143238004?gh_jid=6143238004) |
| `Private Tech & Quant` | **Cloudflare** | People Team Intern, EMEA Employment Compliance & Manager Enablement (Spring 2027) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/cloudflare/jobs/8383449?gh_jid=8383449) |
| `Private Tech & Quant` | **Cloudflare** | Product Manager Intern (2027) - Austin, TX | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/cloudflare/jobs/8274790?gh_jid=8274790) |
| `Private Tech & Quant` | **Cloudflare** | Product Manager Intern (2027) - Lisbon, PT | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/cloudflare/jobs/8332008?gh_jid=8332008) |
| `Private Tech & Quant` | **Cloudflare** | Product Manager Intern (2027) - London, UK | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/cloudflare/jobs/8328914?gh_jid=8328914) |
| `Private Tech & Quant` | **Cloudflare** | Software Engineer Intern (2027) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/cloudflare/jobs/8245197?gh_jid=8245197) |
| `Private Tech & Quant` | **Cloudflare** | Software Engineer Intern (2027) - Austin, TX | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/cloudflare/jobs/8199958?gh_jid=8199958) |
| `Private Tech & Quant` | **Cloudflare** | Software Engineer Intern (2027) - London, UK | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://boards.greenhouse.io/cloudflare/jobs/8245211?gh_jid=8245211) |
| `Private Tech & Quant` | **Datadog** | Applied Science Intern | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://careers.datadoghq.com/detail/8181440/?gh_jid=8181440) |
| `Private Tech & Quant` | **Datadog** | Research Science Intern (PhD) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://careers.datadoghq.com/detail/8288916/?gh_jid=8288916) |
| `Private Tech & Quant` | **Datadog** | Software Engineering Intern | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://careers.datadoghq.com/detail/8114186/?gh_jid=8114186) |
| `Private Tech & Quant` | **MongoDB** | 2027 - AI and People Transformation Intern, NYC | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.mongodb.com/careers/job/?gh_jid=8462940) |
| `Private Tech & Quant` | **MongoDB** | 2027 - Finance Intern, San Francisco | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.mongodb.com/careers/job/?gh_jid=8462946) |
| `Private Tech & Quant` | **MongoDB** | 2027 - Legal Intern, Dublin | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.mongodb.com/careers/job/?gh_jid=8313416) |
| `Private Tech & Quant` | **MongoDB** | 2027 - Summer Software Engineer Intern, Dublin | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.mongodb.com/careers/job/?gh_jid=8267099) |
| `Private Tech & Quant` | **MongoDB** | 2027 - Tax Intern, New York City | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.mongodb.com/careers/job/?gh_jid=8462947) |
| `Private Tech & Quant` | **Coinbase** | Accounting Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8173991?gh_jid=8173991) |
| `Private Tech & Quant` | **Coinbase** | Analytics Engineer Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8175471?gh_jid=8175471) |
| `Private Tech & Quant` | **Coinbase** | Associate Product Manager Intern | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8168322?gh_jid=8168322) |
| `Private Tech & Quant` | **Coinbase** | Forward Deployed Engineer Intern (HR Technology) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8175510?gh_jid=8175510) |
| `Private Tech & Quant` | **Coinbase** | Institutional Operations Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8175569?gh_jid=8175569) |
| `Private Tech & Quant` | **Coinbase** | Internal Audit Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8175432?gh_jid=8175432) |
| `Private Tech & Quant` | **Coinbase** | Machine Learning Engineer Intern | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8175441?gh_jid=8175441) |
| `Private Tech & Quant` | **Coinbase** | Payment Risk Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8175447?gh_jid=8175447) |
| `Private Tech & Quant` | **Coinbase** | People Analytics Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8175517?gh_jid=8175517) |
| `Private Tech & Quant` | **Coinbase** | Policy Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8175556?gh_jid=8175556) |
| `Private Tech & Quant` | **Coinbase** | Sales Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8187551?gh_jid=8187551) |
| `Private Tech & Quant` | **Coinbase** | Security Engineer Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8415869?gh_jid=8415869) |
| `Private Tech & Quant` | **Coinbase** | Software Engineer Intern | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8168315?gh_jid=8168315) |
| `Private Tech & Quant` | **Coinbase** | Strategic Sourcing Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8376084?gh_jid=8376084) |
| `Private Tech & Quant` | **Coinbase** | Tax Information Reporting Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8221241?gh_jid=8221241) |
| `Private Tech & Quant` | **Coinbase** | Tax Operations Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.coinbase.com/careers/positions/8175453?gh_jid=8175453) |
| `Private Tech & Quant` | **Rubrik** | Product Growth Intern (MBA), Summer 2027 | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.rubrik.com/company/careers/departments/job.8224424?gh_jid=8224424) |
| `Private Tech & Quant` | **Rubrik** | Product Management Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.rubrik.com/company/careers/departments/job.8345283?gh_jid=8345283) |
| `Private Tech & Quant` | **Rubrik** | Sales Engineering Intern (London), Summer 2027 | UK | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://www.rubrik.com/company/careers/departments/job.8351223?gh_jid=8351223) |
| `Private Tech & Quant` | **Scale AI** | Finance Fellow - Human Frontier Collective | UK | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://job-boards.greenhouse.io/scaleai/jobs/4565836005) |
| `Private Tech & Quant` | **Scale AI** | Legal Fellow - Human Frontier Collective | UK | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://job-boards.greenhouse.io/scaleai/jobs/4565834005) |
| `Private Tech & Quant` | **Scale AI** | Machine Learning Fellow - Human Frontier Collective | UK | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://job-boards.greenhouse.io/scaleai/jobs/4660340005) |
| `Private Tech & Quant` | **Scale AI** | Machine Learning Research Intern (Summer 2027) | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://job-boards.greenhouse.io/scaleai/jobs/4735665005) |
| `Private Tech & Quant` | **Scale AI** | Medical Fellow - Human Frontier Collective | UK | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://job-boards.greenhouse.io/scaleai/jobs/4591782005) |
| `Private Tech & Quant` | **Scale AI** | Software Engineering Intern (Summer 2027) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://job-boards.greenhouse.io/scaleai/jobs/4730834005) |
| `Private Tech & Quant` | **Scale AI** | STEM Fellow - Human Frontier Collective | UK | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://job-boards.greenhouse.io/scaleai/jobs/4574113005) |
| `Private Tech & Quant` | **Scale AI** | SWE Fellow - Human Frontier Collective | UK | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://job-boards.greenhouse.io/scaleai/jobs/4689947005) |
| `UN & Top NGOs` | **Wikimedia Foundation** | Legal Fellow (Summer 2027) | Global / Remote | No Visa Needed (Remote) | Paid (Company Standard) | `Rolling` | [Portal](https://job-boards.greenhouse.io/wikimedia/jobs/8430554) |
| `Private Tech & Quant` | **Notion** | Software Engineer Intern (Summer 2027) | Europe | No Visa Needed (Remote) | Paid (Company Standard) | `Rolling` | [Portal](https://jobs.ashbyhq.com/notion/3fba1c39-c5cb-47d7-9ad2-1cec4d7e9d0c) |
| `Private Tech & Quant` | **Notion** | Software Engineering Intern, Full Stack (Summer 2027) | Europe | No Visa Needed (Remote) | Paid (Company Standard) | `Rolling` | [Portal](https://jobs.ashbyhq.com/notion/43ffba97-b64a-4c6a-ac13-c803253c9413) |
| `Private Tech & Quant` | **Notion** | Software Engineering Intern, iOS (Summer 2027) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://jobs.ashbyhq.com/notion/27090d0f-07d3-419b-adaa-837b5e22f947) |
| `Private Tech & Quant` | **Notion** | Product Design Intern (Summer 2027) | North America | No Visa Needed (Remote) | Paid (Company Standard) | `Rolling` | [Portal](https://jobs.ashbyhq.com/notion/ea6f01b1-dda2-4b0f-b351-d3e7c5e9c9e9) |
| `Private Tech & Quant` | **Perplexity** | Internship - Search Machine Learning Engineer | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://jobs.ashbyhq.com/Perplexity/9246cf02-26fd-4ae8-90c5-639c6e85e9e2) |
| `Private Tech & Quant` | **Perplexity** | Internship - Search Backend Infra Engineer | Europe | No Visa Needed (Remote) | Paid (Company Standard) | `Rolling` | [Portal](https://jobs.ashbyhq.com/Perplexity/be94e89b-89d5-4f2a-a58b-7929c8d97f92) |
| `UN & Top NGOs` | **OECD (Live Roles)** | Internship Programme | Europe | Check Regional Sponsorship / Campus Track | Paid (OECD Paris Stipend Scale) | `Rolling` | [Portal](https://jobs.smartrecruiters.com/OECD/744000159414159) |
| `Private Tech & Quant` | **Bosch Global** | Sales & Project Management Internship | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://jobs.smartrecruiters.com/BoschGroup/744000167716649) |
| `Private Tech & Quant` | **Bosch Global** | Extracurricular Internship: EMC Test engineer (f/m/div.) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://jobs.smartrecruiters.com/BoschGroup/744000167698280) |
| `Private Tech & Quant` | **Bosch Global** | Production Engineer Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://jobs.smartrecruiters.com/BoschGroup/744000167690021) |
| `Private Tech & Quant` | **Bosch Global** | Internship in GenAI Knowledge Assistant for Engineering | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://jobs.smartrecruiters.com/BoschGroup/744000167685135) |
| `Private Tech & Quant` | **Bosch Global** | Mandatory Internship in Product Management and Digital Strategy | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://jobs.smartrecruiters.com/BoschGroup/744000167675515) |
| `Private Tech & Quant` | **Bosch Global** | [Internship] Digital Engagement & Operations Assistant Intern | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://jobs.smartrecruiters.com/BoschGroup/744000167642602) |
| `Private Tech & Quant` | **Bosch Global** | Undergraduate Placement Year 2027 – Customer Logistics Internship | UK | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://jobs.smartrecruiters.com/BoschGroup/744000167624239) |
| `Private Tech & Quant` | **Bosch Global** | Internship for Batch 2027 (Open for Voluntary Internships) | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://jobs.smartrecruiters.com/BoschGroup/744000167622126) |
| `Private Tech & Quant` | **Bosch Global** | AI-Native Software Engineering Intern | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://jobs.smartrecruiters.com/BoschGroup/744000167596321) |
| `Private Tech & Quant` | **Bosch Global** | Intern, Workshop Network Development & Digital Excellence | Asia-Pacific | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://jobs.smartrecruiters.com/BoschGroup/744000167591909) |
| `Private Tech & Quant` | **Bosch Global** | Administration and Recruitment Support Internship | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://jobs.smartrecruiters.com/BoschGroup/744000167462299) |
| `Private Tech & Quant` | **Bosch Global** | Project management trainee | North America | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://jobs.smartrecruiters.com/BoschGroup/744000167431815) |
| `Private Tech & Quant` | **Bosch Global** | Junior Managers Program (Trainee) - Start your Leadership Journey in Sales Industrial Technology | Europe | Check Regional Sponsorship / Campus Track | Paid (Company Standard) | `Rolling` | [Portal](https://jobs.smartrecruiters.com/BoschGroup/744000167388819) |
<!-- LIVE_TABLE:END -->
---

## Mandatory Disclaimers & Open-Source Limitations

- **Public Sources Only — Not Career, Financial, or Legal Advice:** All listings, funding notes, hiring deltas, role predictions, and benchmark salary bands are aggregated or inferred automatically from public ATS career pages, RSS news feeds, and public job boards.
- **Heuristic Estimates & Incomplete Visibility:** Predicted roles, funding stages, or caution/flag indicators are open-source heuristic estimates — **not** guarantees of active vacancies, compensation, or a company's financial health. Public feeds omit undisclosed bridge rounds, bootstrapped profitability, and private referral hiring.
- **Verify Independently & No Affiliation:** Always confirm eligibility, sponsorship, compensation, and status directly on each company's official career portal or regulatory filings before applying or switching roles. All company names and trademarks belong to their respective owners.
