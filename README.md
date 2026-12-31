# Singapore Cyber Incidents Tracker

**Build #5** in my build-in-public series.

A live, auto-updating infographic of cyber incidents and data breaches publicly disclosed by organisations in Singapore since 24 October 2026.

**Live page:** https://flowstarts2020.github.io/sg-cyber-incidents/ (English, 中文 and Bahasa Melayu: use the buttons at the top, or add `?lang=zh` or `?lang=ms` to the link)

## Latest update: as at 9.10am SGT, 31 Dec 2026

**As at 9.10am Singapore time on 31 Dec 2026: 58 organisations, 6.0M+ records, 40 incidents in December so far.** See the [live page](https://flowstarts2020.github.io/sg-cyber-incidents/) and the [edition PDF](editions/Singapore%20Cyber%20Incidents%2030%20Dec%202026.pdf).

- **Updated (9.10am, 31 Dec): NHG Health** (update disclosed 30 Dec; found late). In an update with Synapxe on 30 Dec, NHG Health said that of the about 1.1 million people whose personal information was accessed through its customer relationship management system, about 246,000 also had Healthier SG information accessed: health screening results (blood pressure, blood glucose, cholesterol), vaccination details, health goals, exercise and weight management plans, and chronic condition admin codes. Preliminary findings say the system was accessed on three occasions in Aug to Sep 2026 by overseas IP addresses misusing a legitimate session key. Clinical records, held separately, were not accessed. NHG Health is contacting the 246,000 people. Count shown: still ~1.1M people. Status: confirmed unauthorised access. Sector: healthcare and care; organisation type: public sector; CII sector. Source: AsiaOne, 30 Dec.
- Third-party providers: still 12. Identity numbers: still 16 of 40 December incidents. Healthcare and care: still 12. CII sectors: still 10.
- Sector map: no change to sector or organisation-type counts; NHG Health is highlighted as updated.
- 31 Dec, 9.10am checks: no new organisations found in news searches (Straits Times via Yahoo News Singapore, CNA, Business Times, AsiaOne, Lianhe Zaobao, Mothership), SGX announcement searches, the Centre for Cybersecurity breach alerts, fmcybersecurity.com, databreaches.news, pixel.sg and wiki.sg. The Star Labs SG Incident Monitor feed and Paul Lee's timeline could not be read this run.
- No change: MoneyMax, Nium (Instarem), Aspial Lifestyle, iChange, NTUC LearningHub, Action for AIDS and Thomson Medical are still under investigation.
- **Earlier editions:** 31 Dec 12.35am added Thomson Medical; 30 Dec 11.40pm added the Singapore Police Force; 9.26pm added Courts, KLP LLP and Rajah & Tann Singapore (found late); 5.20pm added NTUC Health; 9.09am added Advancer Global (found late).
- **Checked, not added:** Simba (breach reported 28 Sep, before the tracker's start), insurers named only as clients of Alliance Medinet (covered by that entry), Bee Cheng Hiang, PDPC undertakings by Stepup (Sup), Meinhardt, Megachem and Noel Gifts (all published before 24 Oct), Harvey Norman, Bolttech, HappyDot, Binance, Ng Teng Fong General Hospital, Standard Chartered, X Star Financial Services, Visa Asia-Pacific, Singapore Land Authority / IBM cloud, Koh Brothers, Boustead Singapore and IHH's Penang hospitals.
- Edition: [`editions/Singapore Cyber Incidents 30 Dec 2026.pdf`](editions/Singapore%20Cyber%20Incidents%2030%20Dec%202026.pdf)

## What it shows

- Every disclosed incident as a card: organisation, sector, disclosure date, number affected (when stated), data involved, and status
- Status colours: **red** = confirmed unauthorised access, **yellow** = confirmed / exfiltrated data, **blue** = still under investigation
- The largest disclosed record counts on one scale
- A sector map of Singapore: every organisation placed in one of 10 sector zones, tagged by organisation type (large enterprise / MNC, SME, start-up, public sector, non-profit), with critical information infrastructure (CII) sectors flagged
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
