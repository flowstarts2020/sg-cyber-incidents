# Singapore Cyber Incidents Tracker

**Build #5** in my build-in-public series.

A live, auto-updating infographic of cyber incidents and data breaches publicly disclosed by organisations in Singapore since 24 October 2026.

**Live page:** https://flowstarts2020.github.io/sg-cyber-incidents/ (English, 中文 and Bahasa Melayu: use the buttons at the top, or add `?lang=zh` or `?lang=ms` to the link)

## Latest update: as at 11.49pm SGT, 31 Dec 2026

**As at 11.49pm Singapore time on 31 Dec 2026: 61 organisations, 6.0M+ records, 43 incidents in December so far.** See the [live page](https://flowstarts2020.github.io/sg-cyber-incidents/) and the [edition PDF](editions/Singapore%20Cyber%20Incidents%2031%20Dec%202026.pdf).

- **Added (11.49pm, 31 Dec): Pick! Network.** The parcel locker operator, a wholly owned subsidiary of IMDA that runs about 1,000 lockers in HDB estates, community clubs and transport nodes, said in a statement late on 31 Dec that its systems operation vendor detected unauthorised access to its integration system on 28 Dec. 224 parcel transaction records and 50 driver records were accessed; they contained mobile numbers and email addresses. No payment details or other personal details were exposed. It disabled the affected portal, strengthened access controls, informed the PDPC, is notifying affected partners and is investigating with IMDA. Count shown: 274 records (added to the records total and the bar chart). Status: confirmed unauthorised access. Sector: digital platforms (a parcel locker platform shared by delivery companies; the aviation and transport zone had no room for another chip); public sector. Source: The Straits Times report of 31 Dec, as republished by Yahoo News Singapore. Disclosure date: 31 Dec.
- **Updated (8.45pm, 31 Dec): MyRepublic (update disclosed 28 Dec; found late).** MyRepublic told Lianhe Zaobao on 28 Dec, and said in media responses on 29 Dec, that the third-party customer support system breached on 14 Dec also held old records of 18,450 broadband-only customers, whom it had earlier said were not affected. Most had names, email addresses and mobile numbers exposed; four also had NRIC numbers exposed. It learned of this on 23 Dec from the vendor's forensic investigation and notified the authorities on 24 Dec; the vendor will delete the broadband customer data. No count has been given for mobile customers. No payment data, bank details or passwords were affected. Count shown: 18,450+ broadband customers (a lower bound; added to the records total and the bar chart). Status: confirmed / exfiltrated data. Sector: telcos and media; large enterprise; CII sector. Now also counted as a third-party provider incident. Sources: Lianhe Zaobao report of 28 Dec, as cited by The Online Citizen (29 Dec); MyRepublic's media responses of 29 Dec, as reported by Portal ERP. Original disclosure date: 18 Dec.
- **Added (8.45pm, 31 Dec): MHC Medical Network.** The healthcare benefits administrator, one of Income Insurance's third-party administrators, said in a notice of 31 Dec that there had been unauthorised access to some of its administrative applications used to manage members' healthcare benefits. It found and contained the access on 24 Dec, engaged an independent cybersecurity firm and notified the PDPC. Income Insurance said policyholders' names, NRIC numbers, email addresses, phone numbers, bank account numbers, policy, claim and payment details, visit dates, medical diagnoses and clinic names may be exposed, and that its own systems were not compromised; it is contacting affected policyholders. Count: number not disclosed. Status: confirmed unauthorised access. Sector: healthcare and care; large enterprise (estimated). Source: The Straits Times report of 31 Dec on Income Insurance's statement. Disclosure date: 31 Dec.
- **Updated (8.45pm, 31 Dec): Cordlife Group.** The Straits Times reported on 31 Dec that data said to be Cordlife's was offered for sale online on 27 Dec by the same seller who listed Action for AIDS data. The seller's claims, including its record count, are not confirmed by Cordlife and are not shown as a count. Status: still under investigation.
- Third-party providers: still 13. Identity numbers: still 17, now of 43 December incidents. Healthcare and care: still 14. CII sectors: still 10.
- Sector map: Pick! Network added to digital platforms (now 4); public sector now 6. The digital platforms zone is slightly wider.
- No change: MoneyMax, Nium (Instarem), Aspial Lifestyle, iChange, NTUC LearningHub, Action for AIDS, Thomson Medical and Cordlife Group are still under investigation.
- **Earlier editions:** 31 Dec 9.08pm check (no new disclosures); 8.45pm updated MyRepublic and Cordlife and added MHC Medical Network; 6.48pm added Cordlife Group; 6.03pm check; 5.40pm updated Action for AIDS; 12.13pm updated Maybank Singapore (MAS and CSA findings); 9.10am updated NHG Health (found late); 12.35am added Thomson Medical.
- **Checked, not added:** Simba (breach reported 28 Sep, before the tracker's start), Income Insurance via DataPost (May 2025) and the traffic police data leak via Toppan Next (Jul 2025), insurers named only as clients of Alliance Medinet (covered by that entry), Bee Cheng Hiang, PDPC undertakings by Stepup (Sup), Meinhardt, Megachem, Noel Gifts and the Singapore Teachers' Co-operative Society (all published before 24 Oct), Harvey Norman, Bolttech, HappyDot, Binance, Ng Teng Fong General Hospital, Standard Chartered, X Star Financial Services, Visa Asia-Pacific, Singapore Land Authority / IBM cloud, Koh Brothers, Boustead Singapore, IHH's Penang hospitals, Lending Bee (named only in a Straits Times report linking it to the same data seller; no company statement or separate report found) and ransomware leak-site claims without confirmation.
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
