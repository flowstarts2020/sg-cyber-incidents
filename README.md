# Singapore Cyber Incidents Tracker

**Build #5** in my build-in-public series.

A live, auto-updating infographic of cyber incidents and data breaches publicly disclosed by organisations in Singapore since 24 October 2026.

**Live page:** https://flowstarts2020.github.io/sg-cyber-incidents/ (English, 中文 and Bahasa Melayu: use the buttons at the top, or add `?lang=zh` or `?lang=ms` to the link)

## Latest update: as at 9.26pm SGT, 30 Dec 2026

**As at 9.26pm Singapore time on 30 Dec 2026: 56 organisations, 6.0M+ records, 38 incidents in December so far.** See the [live page](https://flowstarts2020.github.io/sg-cyber-incidents/) and the [edition PDF](editions/Singapore%20Cyber%20Incidents%2030%20Dec%202026.pdf).

- **Added late: Courts** (disclosed 26 Oct; found late). The PDPC published its enforcement decision on 26 Oct. Ransomware entered through two unpatched, Internet-facing disaster recovery servers around 21 Sep 2022 and encrypted 20 of 26 infected servers. Personal data of 946,972 people was at risk: 941,513 customers (names, ID numbers, addresses, phone numbers, and the last four card digits for some) and 5,459 employees and job applicants. The PDPC found no evidence of exfiltration. Fined S$178,000. Count shown: 947K. Status: confirmed unauthorised access. Sector: retail; organisation type: large enterprise. Sources: PDPC decision [2026] SGPDPC 2 (published 26 Oct); The Straits Times report of 3 Nov.
- **Added late: KLP LLP** (disclosed 26 Oct; found late). The PDPC published its decision on 26 Oct. Ransomware encrypted the audit firm's files on 18 Jan 2024, entering through a former employee's VPN account that had been reactivated by mistake. Names, NRIC, passport and financial data of about 606,619 people were at risk. Fined S$17,500. Count shown: 607K. Status: confirmed unauthorised access. Sector: business services; organisation type: SME (estimated). Source: PDPC decision [2025] SGPDPCS 3 and enforcement page (published 26 Oct).
- **Added late: Rajah & Tann Singapore** (disclosed 25 Nov; found late). The PDPC published its decision on 25 Nov. In Jul 2023 an attacker used a compromised login from an overseas member firm, reached an administrator account and took files from a network server; vendor alerts on 24 to 26 Jul were dismissed. NRIC/FIN/passport, contact, bank, salary and insurance data of up to 143,756 people. Fined S$247,000. Count shown: 144K (the firm says the real number may be lower). Status: confirmed / exfiltrated data. Sector: business services; organisation type: large enterprise. Sources: PDPC decision [2026] SGPDPC 3 (published 25 Nov); The Straits Times report of 26 Nov, as republished by The Star. Leads for all three came from the sgbreaches.com incident list.
- Records total: 6.0M+ across 23 quantified disclosures (was 4.3M+ across 20). October to November now has 18 incidents, five of them made public through PDPC decisions.
- Third-party providers: still 11. Identity numbers: still 15 of 38 December incidents. Healthcare and care: still 11.
- Sector map: Courts added to retail (now 11); KLP LLP and Rajah & Tann added to business services (now 5). Large enterprises now 25, SMEs now 14. The zones were rearranged so the larger retail and business services zones stay on the island.
- 30 Dec checks today: no new same-day disclosures found in news searches (Straits Times via Yahoo News Singapore, CNA, Business Times, AsiaOne, Lianhe Zaobao), SGX announcements, the Star Labs SG Incident Monitor, the Centre for Cybersecurity breach alerts, sgbreaches.com and wiki.sg. Paul Lee's timeline was not reachable this run.
- No change: MoneyMax, Nium (Instarem), Aspial Lifestyle, iChange, NTUC LearningHub and Action for AIDS are still under investigation.
- **30 Dec editions:** 6.08pm check found no new disclosures; 5.20pm added NTUC Health; 12.08pm check found no new disclosures; 9.09am added Advancer Global (disclosed 29 Dec; found late).
- **Checked, not added:** Bee Cheng Hiang (PDPC undertaking reported 1 Oct, before the tracker's start), PDPC undertakings by Stepup (Sup), Meinhardt, Megachem and Noel Gifts (all published before 24 Oct), Harvey Norman, Bolttech, HappyDot, Binance, Ng Teng Fong General Hospital, Standard Chartered, X Star Financial Services, Visa Asia-Pacific, Singapore Land Authority / IBM cloud, Koh Brothers, Boustead Singapore and IHH's Penang hospitals.
- Edition: [`editions/Singapore Cyber Incidents 30 Dec 2026.pdf`](editions/Singapore%20Cyber%20Incidents%2030%20Dec%202026.pdf)

## What it shows

- Every disclosed incident as a compact row (December and October to November alike): organisation, sector, disclosure date, number affected (when stated), data involved, and status
- Status colours: **red** = confirmed unauthorised access, **yellow** = confirmed / exfiltrated data, **blue** = still under investigation
- The largest disclosed record counts on one scale
- A sector map of Singapore: every organisation placed in one of 9 sector zones, tagged by organisation type (large enterprise / MNC, SME, start-up, public sector, non-profit), with critical information infrastructure (CII) sectors flagged
- Patterns: identity-number exposure, third-party provider breaches, sector clusters

## How it updates

A scheduled AI agent (Claude) runs four times a day, at 9am, 12pm, 6pm and 9pm Singapore time. It:

1. Searches Singapore news sources, SGX filings and company and agency statements for new disclosures and for updates to existing ones
2. Verifies each item against at least one reputable source
3. Updates the incident data, recalculates the totals and rebuilds the page and a dated PDF
4. Commits the result here, so the commit history doubles as an audit trail of the tracker itself

On runs with no new disclosures, only the "as at" time is refreshed, so the page always shows when it was last checked.

The agent's full instructions are versioned in [`routine/daily-update-prompt.md`](routine/daily-update-prompt.md), and the rules for placing each organisation on the sector map are in [`routine/page3-classification.md`](routine/page3-classification.md). New organisations must be given a sector and type before the page will build, so none can be left off the map.

## Repo layout

| Path | What it is |
|---|---|
| `index.html` | The live page served by GitHub Pages |
| `editions/` | Dated PDF editions |
| `build/gen.py` | All incident data, sector and organisation-type tags, plus the generator for the three infographic pages |
| `build/sg_outline.json` | Singapore coastline for the sector map, simplified from URA's Master Plan 2014 Subzone Boundary on data.gov.sg (Singapore Open Data Licence v1.0) |
| `build/style.css` | Visual design |
| `build/render.py` | Renders all three pages to PDF (Playwright + Chrome) |
| `build/live.py` | Combines the pages into the responsive live page |
| `routine/daily-update-prompt.md` | The scheduled agent's instructions (Drive and live page IDs left out) |
| `routine/page3-classification.md` | Sector, organisation-type and CII rules for page 3, with the current classification of every organisation |

Rebuild locally: `cd build && python3 gen.py && python3 render.py out.pdf && python3 live.py`

## The series

- **#1** [I Ching Clock](https://github.com/flowstarts2020/iching-clock)
- **#2** [Bible Scripture Clock](https://github.com/flowstarts2020/scripture-clock)
- **#3** [Probation Clock](https://github.com/flowstarts2020/probation-clock)
- **#4** [Rise Again Clock](https://github.com/flowstarts2020/rise-again-clock)
- **#5** Singapore Cyber Incidents Tracker (this build)
- **#6a** [Personal Vulnerability Register](https://github.com/flowstarts2020/personal-vulnerability-register)
- **#6b** [Vendor Risk Register](https://github.com/flowstarts2020/vendor-risk-register)
- **#7** [Heightened Alert Readiness Check](https://github.com/flowstarts2020/heightened-alert-check)
- **#8a** [Action Sprint](https://github.com/flowstarts2020/action-sprint)
- **#8b** [Advice Audit Register](https://github.com/flowstarts2020/advice-audit-register)

## Notes and limits

- **Sources:** compiled from public reporting by The Straits Times, CNA, Business Times, AsiaOne and Lianhe Zaobao, plus SGX announcements and organisation and agency statements. October–November entries and most early December entries come from the "Singapore Cyber Incidents Timeline 2026" compiled by Paul Lee.
- **Dates and counts:** dates are disclosure dates, not intrusion dates. Counts are the organisations' own estimates, and "Number not disclosed" means no public figure was given.
- **Records vs people:** records are not unique people. One person may appear in several breaches.
- **Not an official record:** this is an independent summary of public reporting. Corrections are welcome via Issues.
