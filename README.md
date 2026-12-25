# Singapore Cyber Incidents Tracker

**Build #5** in my build-in-public series.

A live, auto-updating infographic of cyber incidents and data breaches publicly disclosed by organisations in Singapore since 24 October 2026.

**Live page:** https://flowstarts2020.github.io/sg-cyber-incidents/

## Latest update: as at 7pm SGT, 25 Dec 2026

**As at 7pm Singapore time on 25 Dec 2026: 41 organisations, 3.8M+ records, 28 incidents in December so far.** See the [live page](https://flowstarts2020.github.io/sg-cyber-incidents/) and the [edition PDF](editions/Singapore%20Cyber%20Incidents%2024%20Dec%202026.pdf) (the latest disclosure is still 24 Dec, so the edition keeps that date).

- **Added late: Standard Chartered (disclosed 7 Dec; found late).** Standard Chartered suspended internet and mobile banking in Singapore and several other markets on 5 and 6 Dec. In a statement on 7 Dec it said it had detected "unusual but limited activity" affecting retail online banking and had added security controls as a precaution, then restored services in stages. MAS was notified on 5 Dec and said it was following up with the bank. The bank has not said whether customer data or funds were affected, and gave no count. Status: still under investigation. Sources: Bloomberg (via Insurance Journal), Fintech News Singapore (8 Dec), The Star (6 Dec, with MAS comment) and The Edge Malaysia. It is listed under its disclosure date in December and marked NEW.
- **No other new disclosures** were found between the 24 Dec, 4pm edition and this update.
- **Identity numbers:** 11 of the 28 December disclosures involve NRIC, passport or other identity numbers.
- **Third-party providers:** unchanged at 9.
- **Healthcare:** unchanged at 7 healthcare and care organisations.
- **No change** to MoneyMax, Nium (Instarem), Aspial Lifestyle or iChange, which are still under investigation or have no confirmed customer count.
- Previous update (24 Dec): NHG Health added (disclosed 24 Dec, about 1.1 million people).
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
