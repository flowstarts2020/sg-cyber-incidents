# Singapore Cyber Incidents Tracker

**Build #5** in my build-in-public series.

A live, auto-updating infographic of cyber incidents and data breaches publicly disclosed by organisations in Singapore since 24 October 2026.

**Live page:** https://flowstarts2020.github.io/sg-cyber-incidents/ (English, 中文 and Bahasa Melayu: use the buttons at the top, or add `?lang=zh` or `?lang=ms` to the link)

## Latest update: as at 6.03pm SGT, 31 Dec 2026

**As at 6.03pm Singapore time on 31 Dec 2026: 58 organisations, 6.0M+ records, 40 incidents in December so far.** See the [live page](https://flowstarts2020.github.io/sg-cyber-incidents/) and the [edition PDF](editions/Singapore%20Cyber%20Incidents%2030%20Dec%202026.pdf).

- 31 Dec, 6.03pm check: no new disclosures since the 5.40pm edition. Checked news searches (Straits Times via Yahoo News Singapore, CNA, Business Times, AsiaOne, Lianhe Zaobao, The Star), SGX announcement searches, Wiki.sg's 2026 breach list, databreaches.news and fmcybersecurity.com. Paul Lee's timeline could not be read this run (no current version found in search). St Francis Methodist School's PDPC undertaking (published Feb 2026) is out of scope.
- **Updated (5.40pm, 31 Dec): Action for AIDS.** The HIV and STI testing charity said about 2,100 clients have potentially identifiable information (mobile phone numbers or email addresses) in the registration system named in the anonymous ransom email of 28 Dec. The system also holds HIV and STI test results, demographic details and information on sexual health and behaviour; AfA does not routinely collect names or NRIC numbers. AfA says the number of individuals actually affected, if any, has not been established. It has lodged a police report, notified the Communicable Diseases Agency, paused collection of client contact details as a precaution and is contacting clients who may be affected; testing continues. Count shown: number affected not established (about 2,100 is the number of clients with identifiable data in the system, not a confirmed affected count, so it is not added to the records total). Status: still under investigation. Sector: healthcare and care; non-profit. Sources: The Straits Times report of 31 Dec, as republished by Yahoo News Singapore; CNA report of 31 Dec. Disclosure date of the incident: 29 Dec.
- Third-party providers: still 12. Identity numbers: still 16 of 40 December incidents. Healthcare and care: still 12. CII sectors: still 10.
- Sector map: no change to sector or organisation-type counts; Action for AIDS is highlighted as updated.
- 31 Dec, 5.40pm checks: no new organisations found in news searches (Straits Times via Yahoo News Singapore, CNA, Business Times, AsiaOne, Mothership, Lianhe Zaobao, The Star, HardwareZone's December roundup), SGX announcement searches, the Star Labs SG Incident Monitor feed, the Centre for Cybersecurity breach alerts, fmcybersecurity.com and the pwnsy Singapore cyber watch. Paul Lee's timeline could not be read this run (no current version found in search). Entries on pwnsy and fmcybersecurity.com that come only from ransomware leak sites (for example BP Sinopec Marine Fuels, Harry's International, Raffles United Holdings, Detronics) are not added, as no news report or company statement confirms them.
- No change: MoneyMax, Nium (Instarem), Aspial Lifestyle, iChange, NTUC LearningHub and Thomson Medical are still under investigation; Action for AIDS remains under investigation after today's update.
- **Earlier editions:** 31 Dec 12.13pm updated Maybank Singapore (MAS and CSA findings); 9.10am updated NHG Health (246,000 Healthier SG records; found late); 12.35am added Thomson Medical; 30 Dec 11.40pm added the Singapore Police Force; 9.26pm added Courts, KLP LLP and Rajah & Tann Singapore (found late); 5.20pm added NTUC Health.
- **Checked, not added:** Simba (breach reported 28 Sep, before the tracker's start), Income Insurance via DataPost (May 2025) and the traffic police data leak via Toppan Next (Jul 2025), insurers named only as clients of Alliance Medinet (covered by that entry), Bee Cheng Hiang, PDPC undertakings by Stepup (Sup), Meinhardt, Megachem, Noel Gifts and the Singapore Teachers' Co-operative Society (all published before 24 Oct), Harvey Norman, Bolttech, HappyDot, Binance, Ng Teng Fong General Hospital, Standard Chartered, X Star Financial Services, Visa Asia-Pacific, Singapore Land Authority / IBM cloud, Koh Brothers, Boustead Singapore, IHH's Penang hospitals and ransomware leak-site claims without confirmation.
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
