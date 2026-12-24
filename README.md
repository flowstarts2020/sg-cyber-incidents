# Singapore Cyber Incidents Tracker

**Build #5** in my build-in-public series.

A live, auto-updating infographic of cyber incidents and data breaches publicly disclosed by organisations in Singapore since 24 October 2026.

**Live page:** https://flowstarts2020.github.io/sg-cyber-incidents/

## Latest update: as at 4pm SGT, 24 Dec 2026

**As at 4pm Singapore time on 24 Dec 2026: 40 organisations, 3.8M+ records, 27 incidents in December so far.** See the [live page](https://flowstarts2020.github.io/sg-cyber-incidents/) and the [24 Dec edition PDF](editions/Singapore%20Cyber%20Incidents%2024%20Dec%202026.pdf).

- **Added: NHG Health (disclosed 24 Dec).** In a joint statement, NHG Health and Synapxe said the personal data of about 1.1 million people was accessed without authorisation in NHG Health's customer relationship management (CRM) system, which is hosted in an external cloud and used for administrative contact with patients and residents. Synapxe's threat-hunting team found the access on 22 Dec; preliminary findings point to three occasions in August and September 2026. Data accessed: names, contact details, NRIC numbers, age and administrative codes for chronic diseases. Medical records, card and bank details are held in separate systems and were not accessed. Health Minister Ong Ye Kung said the breach came through an Internet-facing feedback survey app, with no evidence so far that data was tampered with, downloaded or exfiltrated, and no ransom demand. The affected account was disabled and the surveys taken offline. Status: confirmed unauthorised access. Source: CNA live report, 24 Dec. It is now the second-largest disclosed count after Changi Airport Group.
- **Healthcare:** 7 healthcare and care organisations now on the tracker: six in October and November, and NHG Health in December.
- **Identity numbers:** 11 of the 27 December disclosures involve NRIC, passport or other identity numbers.
- **Third-party providers:** unchanged at 9. NHG Health's breach came through its own vendor-built app, not a breach at an outside provider.
- **No change** to MoneyMax, Nium (Instarem) or Aspial Lifestyle, which are still under investigation or have no confirmed customer count.
- Previous update (23 Dec): Secura Group added late (disclosed 4 Dec) and CapitaStar added (disclosed 22 Dec).
- Edition: [`editions/Singapore Cyber Incidents 24 Dec 2026.pdf`](editions/Singapore%20Cyber%20Incidents%2024%20Dec%202026.pdf)

## What it shows

- Every disclosed incident as a card: organisation, sector, disclosure date, number affected (when stated), data involved, and status
- Status colours: **red** = confirmed unauthorised access, **yellow** = confirmed / exfiltrated data, **blue** = still under investigation
- The largest disclosed record counts on one scale
- Patterns: identity-number exposure, third-party provider breaches, sector clusters

## How it updates

A scheduled AI agent (Claude) runs every evening, Singapore time. It:

1. Searches Singapore news sources, SGX filings and company and agency statements for new disclosures and for updates to existing ones
2. Verifies each item against at least one reputable source
3. Updates the incident data, recalculates the totals and rebuilds the page and a dated PDF
4. Commits the result here, so the commit history doubles as an audit trail of the tracker itself

Nothing is pushed on days with no new disclosures.

## Repo layout

| Path | What it is |
|---|---|
| `index.html` | The live page served by GitHub Pages |
| `editions/` | Dated PDF editions |
| `build/gen.py` | All incident data, plus the generator for the two infographic pages |
| `build/style.css` | Visual design |
| `build/render.py` | Renders both pages to PDF (Playwright + Chrome) |
| `build/live.py` | Combines both pages into the responsive live page |

Rebuild locally: `cd build && python3 gen.py && python3 render.py out.pdf && python3 live.py`

## The series

- **#1** [I Ching Clock](https://github.com/flowstarts2020/iching-clock)
- **#2** [Bible Scripture Clock](https://github.com/flowstarts2020/scripture-clock)
- **#3** [Probation Clock](https://github.com/flowstarts2020/probation-clock)
- **#4** [Rise Again Clock](https://github.com/flowstarts2020/rise-again-clock)
- **#5** Singapore Cyber Incidents Tracker (this build)
- **#6a** [Personal Vulnerability Register](https://github.com/flowstarts2020/personal-vulnerability-register)
- **#6b** [Vendor Risk Register](https://github.com/flowstarts2020/vendor-risk-register)
- **#7a** [Action Sprint](https://github.com/flowstarts2020/action-sprint)
- **#7b** [Advice Audit Register](https://github.com/flowstarts2020/advice-audit-register)

## Notes and limits

- **Sources:** compiled from public reporting by The Straits Times, CNA, Business Times, AsiaOne and Lianhe Zaobao, plus SGX announcements and organisation and agency statements. October–November entries and most early December entries come from the "Singapore Cyber Incidents Timeline 2026" compiled by Paul Lee.
- **Dates and counts:** dates are disclosure dates, not intrusion dates. Counts are the organisations' own estimates, and "Number not disclosed" means no public figure was given.
- **Records vs people:** records are not unique people. One person may appear in several breaches.
- **Not an official record:** this is an independent summary of public reporting. Corrections are welcome via Issues.
