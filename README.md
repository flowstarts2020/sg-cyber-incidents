# Singapore Cyber Incidents Tracker

**Build #5** in my build-in-public series.

A live, auto-updating infographic of cyber incidents and data breaches publicly disclosed by organisations in Singapore since 24 October 2026.

**Live page:** https://flowstarts2020.github.io/sg-cyber-incidents/

## Latest update: as at 11.30pm SGT, 22 Dec 2026

**As at 11.30pm Singapore time on 22 Dec 2026: 37 organisations, 2.7M+ records, 24 incidents in December so far.** See the [live page](https://flowstarts2020.github.io/sg-cyber-incidents/) and the [22 Dec edition PDF](editions/Singapore%20Cyber%20Incidents%2022%20Dec%202026.pdf).

- **Updated: UOB-Kay Hian now ~95,000 clients affected (from ~85,000).** Its 22 Dec SGX filing, reported by Business Times, said about 10,000 more clients linked to its account opening service were affected by the breach disclosed on 3 Dec. It said there was no evidence of compromised login IDs, passwords or OTPs, or of unauthorised trading. This lifts the quantified total past 2.7M records.
- **Added: Rolex Singapore (disclosed 20 Dec).** On the evening of 20 Dec, Rolex emailed customers that a third party had accessed systems run by its Swiss head office in early December and exported data, including names, phone numbers, emails and partial ID numbers. No passwords or bank details were affected, and the data protection regulator has been notified. No count was given. Status: confirmed / exfiltrated data. Sources: Lianhe Zaobao (20 Dec) and 8world via See Hua (22 Dec) on the customer email; WatchPro on the wider Rolex breach. Added on 22 Dec; dated by disclosure.
- **Identity numbers:** 9 of the 24 December disclosures now involve NRIC, passport or other identity numbers.
- **No change** to MoneyMax, Nium (Instarem) or Aspial Lifestyle, which are still under investigation or have no confirmed customer count.
- Edition: [`editions/Singapore Cyber Incidents 22 Dec 2026.pdf`](editions/Singapore%20Cyber%20Incidents%2022%20Dec%202026.pdf)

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
