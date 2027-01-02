# Singapore Cyber Incidents Tracker

**Build #5** in my build-in-public series.

A live, auto-updating infographic of cyber incidents and data breaches publicly disclosed by organisations in Singapore since 24 October 2026.

**Live page:** https://flowstarts2020.github.io/sg-cyber-incidents/ (English, 中文 and Bahasa Melayu: use the buttons at the top, or add `?lang=zh` or `?lang=ms` to the link)

## Latest update: as at 9.08am SGT, 2 Jan 2027

**As at 9.08am Singapore time on 2 Jan 2027: 64 organisations, 6.0M+ records, 45 incidents in December and 1 so far in January.** See the [live page](https://flowstarts2020.github.io/sg-cyber-incidents/) and the [edition PDF](editions/Singapore%20Cyber%20Incidents%201%20Jan%202027.pdf).

- 2 Jan 2027, 9.08am check: no new disclosures since Singapore Counselling Centre. Checked Straits Times, CNA, AsiaOne, Business Times and Lianhe Zaobao reports of the last 24 hours, Xinhua's 1 Jan roundup, SGX cybersecurity-incident announcements (none new), the sgbreaches.com calendar and incident list, the fmcybersecurity.com list and Paul Lee's timeline (no newer version found in search). Singlife (listed by sgbreaches.com as a 10 Dec statement on a cyber incident and overseas access limits, updated 31 Dec to say names and NRIC numbers of a small number of customers were affected): the statement could not be opened this run and no news report was found, so it is not yet added; to be rechecked. PEM Confinement Nanny Agency (listed by sgbreaches.com for 1 Jan): no company statement or news report found. AirHost, Parnas Hotel, Ahead app and Accor: no Singapore-specific impact found.
- 1 Jan 2027, 9.08pm check: no new disclosures since Singapore Counselling Centre. Checked Straits Times (via Yahoo News Singapore), CNA, AsiaOne, Business Times, Lianhe Zaobao and regional reports (Malay Mail, BusinessMirror, Goody Feed), SGX cybersecurity-incident announcements (via TipRanks), PDPC undertakings, the fmcybersecurity.com Singapore attack list and Paul Lee's timeline (no newer version found in search). Star Labs SG Incident Monitor could not be fetched this run. No statements found from Prudential Singapore or MSIG Singapore about MHC Medical Network.
- **Added: Singapore Counselling Centre (PRIORITY: healthcare).** An unauthorised party accessed Mindlistic, the third-party platform the centre uses for client registration and appointment booking, on 28 Dec; the breach was found the next day. The data was offered for sale on a dark web forum on 29 Dec and the centre received a US$50,000 ransom demand, which it did not pay, on the advice of the police and CSA. About 8,700 clients are affected: 7,062 email addresses only; for 877 clients also names or usernames, phone numbers, dates of birth, counselling profiles and appointment and receipt records; for 780 clients, registration forms, counselling session records or both. Access was closed, the access key disabled and the platform taken offline; the core IT system was not affected. Clients are being notified by email from 1 Jan. Count: ~8,700 clients. Status: confirmed / exfiltrated data. Sector: healthcare and care; SME (estimated). Source: the centre's website statement and reply to The Straits Times, in The Straits Times report of 1 Jan, as republished by Yahoo News Singapore. Disclosed 1 Jan.
- New month: a JANUARY 2027 section is added on page 1; the date range is now 24 Oct 2026 to 1 Jan 2027, and the new edition is dated 1 Jan 2027.
- Third-party providers: now 14 (adds Singapore Counselling Centre via Mindlistic). Healthcare and care: now 15. Identity numbers: still 17 of 45 December incidents (no identity numbers in this one). CII sectors: still 10. Quantified disclosures: now 27; records still 6.0M+.
- Sector map: Singapore Counselling Centre added to healthcare and care (now 15); SMEs now 17.
- No change: MoneyMax, Nium (Instarem), Aspial Lifestyle, iChange, NTUC LearningHub, Action for AIDS, Thomson Medical and Cordlife Group are still under investigation.
- **Earlier editions:** 1 Jan 12.04pm added Plaud (disclosed 31 Dec; found late) (LinkedIn post, plus a short post and a New Year learning post); 11.31am check (no new disclosures); 9.12am added Toku (LinkedIn post, also covering Pick! Network); 31 Dec 11.49pm added Pick! Network; 9.08pm check; 8.45pm updated MyRepublic and Cordlife and added MHC Medical Network; 6.48pm added Cordlife Group; 6.03pm check; 5.40pm updated Action for AIDS; 12.13pm updated Maybank Singapore; 9.10am updated NHG Health (found late); 12.35am added Thomson Medical. 5.31pm added Singapore Counselling Centre (LinkedIn post). 6.08pm check (no new disclosures). 9.08pm check (no new disclosures; LinkedIn wrap-up post: NRIC authentication rule). 2 Jan 8.24am check (morning tip post: scams that reuse stolen data); 9.08am check (morning tip post: keeping a backup way to pay).
- **Checked, not added:** Simba (breach reported 28 Sep, before the tracker's start), Income Insurance via DataPost (May 2025) and the traffic police data leak via Toppan Next (Jul 2025), insurers named only as clients of Alliance Medinet (covered by that entry), Bee Cheng Hiang, PDPC undertakings by Stepup (Sup), Meinhardt, Megachem, Noel Gifts and the Singapore Teachers' Co-operative Society (all published before 24 Oct), Harvey Norman, Bolttech, HappyDot, Binance, Ng Teng Fong General Hospital, Standard Chartered, X Star Financial Services, Visa Asia-Pacific, Singapore Land Authority / IBM cloud, Koh Brothers, Boustead Singapore, IHH's Penang hospitals, Lending Bee (named only in a Straits Times report linking it to the same data seller; no company statement or separate report found), Prudential Singapore and MSIG Singapore (listed by fmcybersecurity.com as affected via MHC Medical Network; no statement or news report found), a JETRO survey data leak (no Singapore-specific impact found), Zoho, Blackboard and other global incidents without confirmed Singapore impact, and ransomware leak-site claims without confirmation.
- Edition: [`editions/Singapore Cyber Incidents 1 Jan 2027.pdf`](editions/Singapore%20Cyber%20Incidents%201%20Jan%202027.pdf)

## What it shows

- Every disclosed incident as a card: organisation, sector, disclosure date, number affected (when stated), data involved, and status
- Status colours: **red** = confirmed unauthorised access, **yellow** = confirmed / exfiltrated data, **blue** = still under investigation
- The largest disclosed record counts on one scale
- A sector map of Singapore: every organisation placed in one of 10 sector zones, tagged by organisation type (large enterprise / MNC, SME, start-up, public sector, non-profit), with critical information infrastructure (CII) sectors flagged
- Patterns: identity-number exposure, third-party provider breaches, sector clusters

## News ticker

A scrolling bar of headlines, one per organisation, newest first. It runs along the bottom of the live page and on its own page:

**Ticker page:** https://flowstarts2020.github.io/sg-cyber-incidents/ticker.html (every incident as a list, with the bar scrolling below it)

**Bar only:** https://flowstarts2020.github.io/sg-cyber-incidents/ticker.html?overlay=1

- **On a screen:** open the link and press F11 for full screen.
- **Over a video or stream:** in OBS Studio, add a Browser source, paste the bar-only link and set the size to 1920 x 1080. The background is transparent.
- **Options:** `latest=10` scrolls only the newest 10 incidents, and `speed=180` scrolls faster (the default is 120). For example: `ticker.html?overlay=1&latest=10&speed=180`.
- **Languages:** English, 中文 and Bahasa Melayu. On the live page the bar follows the language buttons. On its own, add `lang=zh` or `lang=ms`, for example `ticker.html?overlay=1&lang=zh`; the ticker page also has language buttons at the top.

Incidents from the latest disclosure date are shown in red.

An open ticker checks for new headlines every 5 minutes, so there is no need to refresh it.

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
| `ticker.html`, `ticker.js`, `ticker.json` | The news ticker: its own page, the scrolling bar and the headlines it reads |
| `build/headlines.py` | One short ticker headline per organisation |
| `build/headlines_i18n.py` | The Chinese and Malay versions of each ticker headline |
| `build/ticker.py` | Builds `ticker.json` (English, Chinese and Malay) from `gen.py`, `headlines.py` and `headlines_i18n.py` |
| `build/live.py` | Combines the pages into the responsive live page |
| `routine/daily-update-prompt.md` | The scheduled agent's instructions (Drive and live page IDs left out) |
| `routine/page3-classification.md` | Sector, organisation-type and CII rules for page 3, with the current classification of every organisation |

Rebuild locally: `cd build && python3 gen.py && python3 render.py out.pdf && python3 live.py && python3 ticker.py`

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
