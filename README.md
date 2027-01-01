# Singapore Cyber Incidents Tracker

**Build #5** in my build-in-public series.

A live, auto-updating infographic of cyber incidents and data breaches publicly disclosed by organisations in Singapore since 24 October 2026.

**Live page:** https://flowstarts2020.github.io/sg-cyber-incidents/ (English, 中文 and Bahasa Melayu: use the buttons at the top, or add `?lang=zh` or `?lang=ms` to the link)

## Latest update: as at 11.31am SGT, 1 Jan 2027

**As at 11.31am Singapore time on 1 Jan 2027: 62 organisations, 6.0M+ records, 44 incidents in December.** See the [live page](https://flowstarts2020.github.io/sg-cyber-incidents/) and the [edition PDF](editions/Singapore%20Cyber%20Incidents%2031%20Dec%202026.pdf).

- 1 Jan 2027, 11.31am check: no new disclosures since Toku. Checked news (Straits Times, CNA, AsiaOne, Business Times, Lianhe Zaobao via search), SGX filings via TipRanks, the fmcybersecurity.com and Centre for Cybersecurity lists, and sector searches. Paul Lee's timeline could not be reached. LinkedIn post written for this edition.
- **Added (9.12am, 1 Jan): Toku.** The Singapore-headquartered customer experience platform, listed on SGX Catalist, said in an SGX filing of 31 Dec that there had been unauthorised access to some group systems, beginning on 30 Dec: servers running an older version of its contact centre platform and a cloud account. Personal data and system credentials were copied. Toku has notified two customers known so far to be affected; the full extent is not yet established. Several affected servers are offline and exposed credentials are being replaced; it is investigating with its cloud provider and cannot yet assess the operational or financial impact. Count: not disclosed. Status: confirmed / exfiltrated data. Sector: digital platforms; SME. Source: Toku's SGX filing as reported by TipRanks (31 Dec); lead from the fmcybersecurity.com Singapore attack list. Disclosed 31 Dec.
- Third-party providers: still 13. Identity numbers: still 17, now of 44 December incidents. Healthcare and care: still 14. CII sectors: still 10.
- LinkedIn post: written for this edition (short format), covering Toku and Pick! Network.
- Sector map: Toku added to digital platforms (now 5); SMEs now 16. The business services zone moved slightly down to make room.
- No change: MoneyMax, Nium (Instarem), Aspial Lifestyle, iChange, NTUC LearningHub, Action for AIDS, Thomson Medical and Cordlife Group are still under investigation.
- **Earlier editions:** 31 Dec 11.49pm added Pick! Network; 9.08pm check (no new disclosures); 8.45pm updated MyRepublic and Cordlife and added MHC Medical Network; 6.48pm added Cordlife Group; 6.03pm check; 5.40pm updated Action for AIDS; 12.13pm updated Maybank Singapore (MAS and CSA findings); 9.10am updated NHG Health (found late); 12.35am added Thomson Medical.
- **Checked, not added:** Simba (breach reported 28 Sep, before the tracker's start), Income Insurance via DataPost (May 2025) and the traffic police data leak via Toppan Next (Jul 2025), insurers named only as clients of Alliance Medinet (covered by that entry), Bee Cheng Hiang, PDPC undertakings by Stepup (Sup), Meinhardt, Megachem, Noel Gifts and the Singapore Teachers' Co-operative Society (all published before 24 Oct), Harvey Norman, Bolttech, HappyDot, Binance, Ng Teng Fong General Hospital, Standard Chartered, X Star Financial Services, Visa Asia-Pacific, Singapore Land Authority / IBM cloud, Koh Brothers, Boustead Singapore, IHH's Penang hospitals, Lending Bee (named only in a Straits Times report linking it to the same data seller; no company statement or separate report found), Prudential Singapore and MSIG Singapore (listed by fmcybersecurity.com as affected via MHC Medical Network; no statement or news report found), a JETRO survey data leak (no Singapore-specific impact found), Zoho, Blackboard and other global incidents without confirmed Singapore impact, and ransomware leak-site claims without confirmation.
- Edition: [`editions/Singapore Cyber Incidents 31 Dec 2026.pdf`](editions/Singapore%20Cyber%20Incidents%2031%20Dec%202026.pdf)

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
