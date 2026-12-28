# Singapore Cyber Incidents Tracker

**Build #5** in my build-in-public series.

A live, auto-updating infographic of cyber incidents and data breaches publicly disclosed by organisations in Singapore since 24 October 2026.

**Live page:** https://flowstarts2020.github.io/sg-cyber-incidents/

## Latest update: as at 10pm SGT, 28 Dec 2026

**As at 10pm Singapore time on 28 Dec 2026: 45 organisations, 3.8M+ records, 30 incidents in December so far.** See the [live page](https://flowstarts2020.github.io/sg-cyber-incidents/) and the [edition PDF](editions/Singapore%20Cyber%20Incidents%2027%20Dec%202026.pdf).

- **Updated: Mount Alvernia Hospital** (private hospital, disclosed 26 Dec). AsiaOne and CNA reported on 28 Dec that unauthorised access to the hospital's online services portal, found on 24 Dec, may have exposed about 12,300 patients' names, phone numbers, encrypted NRIC and dates of birth (preliminary findings). The hospital says there is no evidence that medical records or financial information were accessed, and patient care is unaffected. It notified CSA, PDPC, the police and MOH. Count shown: ~12,300 patients. Status changed from still under investigation to confirmed unauthorised access. Sector: healthcare; organisation type: non-profit. Sources: AsiaOne (28 Dec, 6.06pm) and CNA (28 Dec).
- **Quantified disclosures:** now 17 (Mount Alvernia added to the bar chart); total still 3.8M+.
- **Identity numbers:** now 12 of the 30 December disclosures (Mount Alvernia, encrypted NRIC).
- **Sector map:** sector and organisation-type counts unchanged; Mount Alvernia's dot is now red.
- **28 Dec, 9pm edition: no new disclosures** since the 27 Dec, 11.30pm edition. Checked news, SGX filings and the sgai.sg, cyberg7, pixel.sg, Centre for Cybersecurity and wiki.sg breach lists. The 27 Dec Police and CSA statement on AI attack tools names no organisations. Standard Chartered (login outages reported 28 Dec) is still not added, as no breach has been confirmed. Only the "as at" time changed; all counts are unchanged.
- **Latest addition (27 Dec, 11.30pm edition): Maybank Singapore** (bank, disclosed 27 Dec). Maybank detected unusual activities and transactions on some individual customers' Maybank2u SG Web banking accounts on 24 Dec and suspended Web banking access. About 1,160 customers experienced unauthorised activity; 138 of them had unauthorised fund transfers totalling S$227,000, which Maybank says it will reimburse. Online transfer limits were cut (S$800 for individuals on the app, S$50,000 daily for corporate customers); mobile banking, card and ATM services remain available. Maybank is working with MAS, CSA and the police. Whether personal data was accessed was not stated. Count shown: ~1,160 customers. Status: confirmed unauthorised access. Sector: financial services; organisation type: large enterprise / MNC; banking CII sector. Source: The Business Times report of 27 Dec. First incident on the tracker with a confirmed loss of customer money.
- **9pm edition (same day):** added late DCS Card Centre (disclosed 26 Oct; found late) and GMP Recruitment Services (disclosed 25 Nov; found late), both from PDPC voluntary undertakings. Details in the next two bullets.
- **Added late: DCS Card Centre** (credit and charge card issuer, disclosed 26 Oct; found late). PDPC published a voluntary undertaking from DCS Card Centre on 26 Oct. Per MediaNama's report of 31 Oct on that undertaking, internal API endpoints of its cloud-hosted card management system became reachable from the internet after IP whitelisting was removed in Dec 2025, and were exploited on 19 Feb 2026. Data involved: names, addresses, emails, passport and other ID numbers, mobile numbers, birth dates and nationality; for a smaller group, income details and full card numbers without CVV. Count: 22,076 people. Status: confirmed / exfiltrated data. Sector: financial services; organisation type: SME (estimated). Sources: PDPC undertaking page (26 Oct), MediaNama (31 Oct). Lead from the cyberg7 and sgai.sg breach lists.
- **Added late: GMP Recruitment Services** (recruitment agency, disclosed 25 Nov; found late). PDPC published a voluntary undertaking on 25 Nov stating that GMP Recruitment Services notified it of a ransomware incident that encrypted, and likely exfiltrated, personal data on its server. No count is shown, as the figure in third-party summaries could not be checked against the undertaking. Status: confirmed / exfiltrated data. Sector: business services; organisation type: SME (estimated). Source: PDPC undertaking page (25 Nov). Lead from the cyberg7 and sgai.sg breach lists.
- **Quantified disclosures:** now 16 (DCS Card Centre and Maybank Singapore added to the bar chart); total still 3.8M+.
- **Identity numbers:** 11 of the 30 December disclosures (Maybank did not report identity numbers).
- **Third-party providers:** unchanged at 9. **Healthcare:** unchanged at 8.
- **Sector map:** Maybank Singapore and DCS Card Centre added to financial services (now 10); CII sector count now 9 with Maybank; GMP Recruitment Services added to the former "Security services" zone, renamed "Business services" (now 2). SMEs now 12; large enterprises now 20.
- **No change** to MoneyMax, Nium (Instarem), Aspial Lifestyle, iChange which are still under investigation or have no confirmed customer count.
- **Label:** the page-2 subtitle and the footnote now say the tracker includes incidents first made public through PDPC decisions, which took place months before disclosure.
- **Checked, not added:** X Star Financial Services (PDPC undertaking of 26 Oct; incident details found only on aggregator sites so far) and Visa Asia-Pacific (vendor incident with no confirmed Singapore-specific impact).
- Earlier update (27 Dec, 1.30pm): added Wego (hotel booking system flaw); page 3 sector map added later that afternoon.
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
