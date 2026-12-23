# Singapore Cyber Incidents Tracker

**Build #5** in my build-in-public series.

A live, auto-updating infographic of cyber incidents and data breaches publicly disclosed by organisations in Singapore since 24 October 2026.

**Live page:** https://flowstarts2020.github.io/sg-cyber-incidents/

## Latest update: as at 9pm SGT, 23 Dec 2026

**As at 9pm Singapore time on 23 Dec 2026: 39 organisations, 2.7M+ records, 26 incidents in December so far.** See the [live page](https://flowstarts2020.github.io/sg-cyber-incidents/) and the [22 Dec edition PDF](editions/Singapore%20Cyber%20Incidents%2022%20Dec%202026.pdf).

- **Added late: Secura Group (disclosed 4 Dec).** This isn't a new incident. Secura, an SGX Catalist-listed security services firm, disclosed it in an SGX filing on 4 Dec, and earlier runs of the tracker missed it. An unauthorised party got into the Microsoft 365 account of Reliance Advisory Services, which Secura used to hire to count votes at its shareholder meetings. Documents were taken and published, including Secura's shareholder register as at April 2023: 1,506 shareholders' names, ID numbers, residential addresses, contact details and shareholdings. Secura says its own IT systems were not involved and operations are unaffected. Status: confirmed / exfiltrated data. Sources: Secura's SGX announcement, as reported by TipRanks and listed on the Star Labs SG Incident Monitor. Dated by disclosure, so it appears under 4 Dec.
- **Added earlier today: CapitaStar, CapitaLand's rewards app (disclosed 22 Dec).** Unauthorised access was found on 20 Dec and the app was taken offline on 21 Dec; members were emailed and the PDPC notified on 22 Dec. Names, emails and mobile numbers were accessed, and eCapitaVouchers were redeemed from some accounts, with balances being restored. CapitaLand says no card data or login details were affected. Count not disclosed. Status: confirmed unauthorised access. Sources: The Straits Times, CNA and Business Times, 23 Dec.
- **Third-party providers:** 9 incidents now trace back to an outside provider rather than the organisation's own systems. Secura is the new one.
- **Identity numbers:** 10 of the 26 December disclosures involve NRIC, passport or other identity numbers.
- **No change** to MoneyMax, Nium (Instarem) or Aspial Lifestyle, which are still under investigation or have no confirmed customer count.
- Edition: [`editions/Singapore Cyber Incidents 22 Dec 2026.pdf`](editions/Singapore%20Cyber%20Incidents%2022%20Dec%202026.pdf). The filename stays at 22 Dec because that is still the latest disclosure date.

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
