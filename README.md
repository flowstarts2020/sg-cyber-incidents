# Singapore Cyber Incidents Tracker

**Build #5** in my build-in-public series.

A live, auto-updating infographic of cyber incidents and data breaches publicly disclosed by organisations in Singapore since 24 October 2026.

**Live page:** https://flowstarts2020.github.io/sg-cyber-incidents/

## Latest update: as at 1.30pm SGT, 27 Dec 2026 (sector map added 3.50pm, redrawn 4.10pm)

**As at 1.30pm Singapore time on 27 Dec 2026: 42 organisations, 3.8M+ records, 29 incidents in December so far.** See the [live page](https://flowstarts2020.github.io/sg-cyber-incidents/) and the [edition PDF](editions/Singapore%20Cyber%20Incidents%2027%20Dec%202026.pdf).

- **New page 3: who was hit, by sector.** A map of Singapore divided into 9 sector zones, with all 42 organisations placed in their sector. Each one shows its incident status and an organisation-type tag: large enterprise / MNC (19), SME (10), start-up (7), public sector (3) and non-profit (3). The 3 largest sectors are retail, F&B and brands (9), healthcare and care (8) and financial services (8). A separate panel flags the 8 organisations that operate in critical information infrastructure (CII) sectors. None of them reported any impact on operational technology (OT); every incident hit IT systems. Zones show sectors, not where incidents happened. The map uses Singapore's real coastline with Pulau Ubin, Pulau Tekong and the southern islands, plus a coordinate grid, north arrow and scale bar. Sector and type are this tracker's own classification from public information, and size is estimated where a company doesn't publish it. No new disclosures were found between 1.30pm and 3.50pm.
- **Added: Wego** (travel booking platform, disclosed 27 Dec). Wego emailed customers that a flaw in its hotel booking system was exploited on 22 Dec, letting an unauthorised party view booking records. Data involved: names of the contact person and guests, email addresses, phone numbers, nationality, hotel and stay dates, and the last four digits of credit cards. Wego says passwords and full card numbers were not accessed, and it has fixed the flaw and blocked the source. Number not disclosed. Status: confirmed unauthorised access. Source: AsiaOne report of 27 Dec on Wego's customer email.
- **Identity numbers:** 11 of the 29 December disclosures involve NRIC, passport or other identity numbers (Wego's notice lists nationality, not ID numbers).
- **Third-party providers:** unchanged at 9. **Healthcare:** unchanged at 8.
- **No change** to MoneyMax, Nium (Instarem), Aspial Lifestyle, iChange or Mount Alvernia Hospital, which are still under investigation or have no confirmed customer count.
- Previous update (26 Dec): added Mount Alvernia Hospital (IT security incident under investigation).
- Edition: [`editions/Singapore Cyber Incidents 27 Dec 2026.pdf`](editions/Singapore%20Cyber%20Incidents%2027%20Dec%202026.pdf)

## What it shows

- Every disclosed incident as a card: organisation, sector, disclosure date, number affected (when stated), data involved, and status
- Status colours: **red** = confirmed unauthorised access, **yellow** = confirmed / exfiltrated data, **blue** = still under investigation
- The largest disclosed record counts on one scale
- A sector map of Singapore: every organisation placed in one of 9 sector zones, tagged by organisation type (large enterprise / MNC, SME, start-up, public sector, non-profit), with critical information infrastructure (CII) sectors flagged
- Patterns: identity-number exposure, third-party provider breaches, sector clusters

## How it updates

A scheduled AI agent (Claude) runs every evening, Singapore time. It:

1. Searches Singapore news sources, SGX filings and company and agency statements for new disclosures and for updates to existing ones
2. Verifies each item against at least one reputable source
3. Updates the incident data, recalculates the totals and rebuilds the page and a dated PDF
4. Commits the result here, so the commit history doubles as an audit trail of the tracker itself

Nothing is pushed on days with no new disclosures.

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
