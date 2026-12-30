# Singapore Cyber Incidents Tracker

**Build #5** in my build-in-public series.

A live, auto-updating infographic of cyber incidents and data breaches publicly disclosed by organisations in Singapore since 24 October 2026.

**Live page:** https://flowstarts2020.github.io/sg-cyber-incidents/ (English, 中文 and Bahasa Melayu: use the buttons at the top, or add `?lang=zh` or `?lang=ms` to the link)

## Latest update: as at 12.08pm SGT, 30 Dec 2026

**As at 12.08pm Singapore time on 30 Dec 2026: 52 organisations, 4.3M+ records, 37 incidents in December so far.** See the [live page](https://flowstarts2020.github.io/sg-cyber-incidents/) and the [edition PDF](editions/Singapore%20Cyber%20Incidents%2029%20Dec%202026.pdf).

- **30 Dec, 12.08pm check: no new disclosures** since Advancer Global (9.09am edition). Checked: Straits Times (incl. Yahoo News Singapore), CNA, Business Times, AsiaOne and Lianhe Zaobao for the last 24 hours; SGX announcements and filing summaries (MiniChart, TipRanks, The Edge Singapore); the Centre for Cybersecurity breach alerts, fmcybersecurity.com Singapore list and wiki.sg 2026 breach list (every Singapore entry from 24 Oct onward is either listed or was checked and not added); sector searches for clinics, charities and schools; and status updates for entries under investigation. Paul Lee's latest timeline could not be found through search this run.
- **Added late: Advancer Global** (staffing and facilities management firm listed on SGX, disclosed 29 Dec; found late). In an SGX announcement on 29 Dec, Advancer Global said an unidentified third party accessed information in its enterprise resource planning (ERP) system, facilities management dashboard and time management systems without authorisation. Reuters reported the breach was detected on Saturday 26 Dec. Preliminary findings put the number of affected individuals at about 8,000; data that may be involved includes names, personal identification, contact details and bank information of employees and customers. The company engaged independent cybersecurity and forensic specialists, notified the police on 28 Dec and PDPC on 29 Dec, and said business operations were not significantly affected and its accounting and financial reporting systems were not affected. Count shown: ~8,000 individuals. Status: confirmed unauthorised access. Sector: business services; organisation type: SME (estimated). Sources: the SGX filing of 29 Dec as reported by TipRanks, and Reuters, 29 Dec. Lead from the fmcybersecurity.com Singapore attack list.
- Records total: 4.3M+ across 19 quantified disclosures.
- Third-party providers: still 11. Identity numbers: now 14 of 37 December incidents (Advancer Global's filing mentions personal identification details). Healthcare and care: still 10.
- Sector map: Advancer Global added to business services (now 3); SMEs now 13. To keep every zone on the island, business services moved to the centre (beside financial services), telcos and media moved east, and aviation and transport moved slightly down.
- No change: MoneyMax, Nium (Instarem), Aspial Lifestyle, iChange, NTUC LearningHub and Action for AIDS are still under investigation. For Action for AIDS, The Straits Times reported on 29 Dec that the alleged hacker offered data on a dark web forum; AfA has not confirmed the claim or given a count, so no count is shown.
- **29 Dec editions:** added Action for AIDS (9.20pm), Singapore Pools (about 494,000 people; 6.45pm, details 7.40pm), CTC Travel (disclosed 27 Dec; found late; 4pm), Parkway Pantai (1.45pm), NTUC LearningHub (1.30pm) and Endowus (11.30am).
- **Checked, not added:** Bee Cheng Hiang (PDPC undertaking reported 1 Oct, before the tracker's start), Harvey Norman, Bolttech, HappyDot, Ng Teng Fong General Hospital, Standard Chartered, X Star Financial Services, Visa Asia-Pacific, Singapore Land Authority / IBM cloud, Koh Brothers and IHH's Penang hospitals.
- Edition: [`editions/Singapore Cyber Incidents 29 Dec 2026.pdf`](editions/Singapore%20Cyber%20Incidents%2029%20Dec%202026.pdf)

## What it shows

- Every disclosed incident as a card: organisation, sector, disclosure date, number affected (when stated), data involved, and status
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
