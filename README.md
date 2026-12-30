# Singapore Cyber Incidents Tracker

**Build #5** in my build-in-public series.

A live, auto-updating infographic of cyber incidents and data breaches publicly disclosed by organisations in Singapore since 24 October 2026.

**Live page:** https://flowstarts2020.github.io/sg-cyber-incidents/ (English, 中文 and Bahasa Melayu: use the buttons at the top, or add `?lang=zh` or `?lang=ms` to the link)

## Latest update: as at 6.08pm SGT, 30 Dec 2026

**As at 6.08pm Singapore time on 30 Dec 2026: 53 organisations, 4.3M+ records, 38 incidents in December so far.** See the [live page](https://flowstarts2020.github.io/sg-cyber-incidents/) and the [edition PDF](editions/Singapore%20Cyber%20Incidents%2030%20Dec%202026.pdf).

- 30 Dec 2026, 6.08pm check: no new disclosures since NTUC Health. Checked news searches (Straits Times via Yahoo News Singapore, CNA, Business Times, AsiaOne, Lianhe Zaobao), SGX announcements, the Centre for Cybersecurity breach alerts, the fmcybersecurity.com Singapore list and the wiki.sg 2026 list; Paul Lee's timeline was not reachable this run. Shanghai Tunnel Engineering (April 2026) and the Canvas / NUS incident (May 2026) are before the tracker's start.
- **Added (5.20pm): NTUC Health** (eldercare and nursing home operator, disclosed 30 Dec). In a Facebook statement on 30 Dec, NTUC Health said it was investigating unauthorised access to its visitor management system, used for site access and visitor registration at six of its nursing homes (with co-located day rehab centres and a senior care centre). It became aware of the incident on 18 Dec. About 4,000 profiles of clients, visitors and staff may have been exposed: names, NRIC numbers, phone numbers and dates of birth. The system is separate from its care systems and holds no clinical, medical or financial records. The self-registration portal was taken offline, suspicious activity was blocked and external forensic specialists were engaged; MOH, CSA and PDPC were notified, and affected people will be contacted in the coming weeks. Count shown: ~4,000 profiles. Status: confirmed unauthorised access. Sector: healthcare and care; organisation type: non-profit (social enterprise co-operative). Sources: AsiaOne, 30 Dec; The Business Times, 30 Dec, crediting The Straits Times.
- Records total: 4.3M+ across 20 quantified disclosures.
- Healthcare and care: now 11 (NTUC Health added). Identity numbers: now 15 of 38 December incidents. Third-party providers: still 11.
- Sector map: NTUC Health added to healthcare and care (now 11); non-profits now 5. The healthcare zone now uses four wider columns and sits slightly higher so it stays on the island.
- Chinese page: the page-1 headline now reads "430万+个人数据泄露。" (from a reader's suggestion), sized to fit on one line.
- No change: MoneyMax, Nium (Instarem), Aspial Lifestyle, iChange, NTUC LearningHub and Action for AIDS are still under investigation.
- **30 Dec editions:** 12.08pm check found no new disclosures; 9.09am added Advancer Global (disclosed 29 Dec; found late).
- **Checked, not added:** Bee Cheng Hiang (PDPC undertaking reported 1 Oct, before the tracker's start), Harvey Norman, Bolttech, HappyDot, Ng Teng Fong General Hospital, Standard Chartered, X Star Financial Services, Visa Asia-Pacific, Singapore Land Authority / IBM cloud, Koh Brothers, Boustead Singapore (overseas unit, SGX filing of 18 Sep) and IHH's Penang hospitals.
- Edition: [`editions/Singapore Cyber Incidents 30 Dec 2026.pdf`](editions/Singapore%20Cyber%20Incidents%2030%20Dec%202026.pdf)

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
