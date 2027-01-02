# Singapore Cyber Incidents Tracker

**Build #5** in my build-in-public series.

A live, auto-updating infographic of cyber incidents and data breaches publicly disclosed by organisations in Singapore since 24 October 2026.

**Live page:** https://flowstarts2020.github.io/sg-cyber-incidents/ (English, 中文 and Bahasa Melayu: use the buttons at the top, or add `?lang=zh` or `?lang=ms` to the link)

## Latest update: as at 11.42pm SGT, 2 Jan 2027

**As at 11.42pm Singapore time on 2 Jan 2027: 66 organisations, 6.0M+ records, 45 incidents in December and 3 so far in January.** See the [live page](https://flowstarts2020.github.io/sg-cyber-incidents/) and the [edition PDF](editions/Singapore%20Cyber%20Incidents%202%20Jan%202027.pdf).

- **SimplyGo (disclosed 2 Jan) (PRIORITY: land transport, a critical information infrastructure sector; attempted unauthorised transactions; app suspended).** SimplyGo's media statement of 2 Jan describes two separate incidents. On 30 Dec it detected unusual account activity: an unauthorised party accessed 10 customer accounts and tried to make transactions, which existing safeguards blocked; no customer funds were lost, and bank account and card details were protected by data masking. The SimplyGo app was suspended and restored at 11.30am on 31 Dec. On 31 Dec it found that about 12,600 photos of NSF concession cardholders (born 2006 to 2008) had been accessed through the photo preview function of the concession card application portal between September and November; names, NRIC numbers and payment details were not accessed. The preview function is being removed, affected customers will be emailed, the authorities have been informed and it is investigating with LTA. Count: ~12,600 photos (plus 10 accounts). Status: confirmed unauthorised access. Sector: aviation and transport; public sector (LTA subsidiary); in a CII sector (land transport). Source: CNA's report of 2 Jan, as republished by Head Topics and Red Hot Singapore. Disclosed 2 Jan. Found after the 9.08pm check, when Alan flagged the CNA report.
- 2 Jan 2027, 9.08pm check: no new disclosures found at the time (SimplyGo's statement was missed). Crypto.com (Singapore-headquartered) said on 31 Dec that Exchange customers' transaction data may have been affected by a breach at its vendor ScyllaDB; no Singapore-specific impact stated, not added for now. A dark-web listing of Mount Alvernia Hospital records (ByteWire, 1 Jan) does not change that entry.
- **Plaud update (reported 1 Jan; found late).** The files accessed in its AWS cloud storage were recordings, transcriptions and AI summaries belonging to some customers (the card previously said only "files"). Count: not disclosed. Status: confirmed unauthorised access (unchanged). Sector: digital platforms; start-up. Sources: CNA's report of 1 Jan ("user data including recordings and transcripts accessed"), as listed by databreaches.news, and Plaud's website notice as reported by The Verge and summarised by The Hack Academy. The Straits Times report of 1 Jan said only that some users' files were involved. No other totals change: still 65 organisations, 6.0M+ records, 45 incidents in December and 2 so far in January.
- Layout (2 Jan, 1pm, at Alan's request): incidents are now shown newest first. January 2027 comes before December, and cards within each month and the October to November rows run from the latest disclosure date to the earliest. No entries changed.
- **Added late: PEM Confinement Nanny Agency (disclosed 1 Jan; found late) (PRIORITY: healthcare and care; expected due dates are pregnancy data).** On the evening of 1 Jan the agency emailed clients that hackers had broken into its database and stolen client data. Data possibly involved: names, email addresses, phone numbers, NRIC numbers, home addresses and expected due dates. It says bank account details were not leaked and confinement nanny and domestic helper bookings were not affected. It reported the incident to the police and the PDPC and strengthened the affected systems. Count: not disclosed. Status: confirmed / exfiltrated data. Sector: healthcare and care (care agency); SME (estimated). Source: the agency's client email as reported by Lianhe Zaobao on 1 Jan, as republished by xinjiapo.news on 1 Jan; lead from the sgbreaches.com incident list. Disclosed 1 Jan.
- Healthcare and care: still 16. Identity numbers: still 17 of 45 December incidents; January so far 1 of 3 (PEM Confinement Nanny Agency; SimplyGo says NRIC numbers were not accessed). Third-party providers: still 14. CII sectors: now 11 (SimplyGo added; land transport added to the CII sector list). Quantified disclosures: now 28; records still 6.0M+ (about 6.08M).
- Sector map: SimplyGo added to aviation and transport (now 5; the zone now uses three columns and the Changi Airport chip is labelled "Changi"); public sector now 7.
- No change: MoneyMax, Nium (Instarem), Aspial Lifestyle, iChange, NTUC LearningHub, Action for AIDS, Thomson Medical and Cordlife Group are still under investigation.
- **Earlier editions:** 1 Jan 12.04pm added Plaud (disclosed 31 Dec; found late) (LinkedIn post, plus a short post and a New Year learning post); 11.31am check (no new disclosures); 9.12am added Toku (LinkedIn post, also covering Pick! Network); 31 Dec 11.49pm added Pick! Network; 9.08pm check; 8.45pm updated MyRepublic and Cordlife and added MHC Medical Network; 6.48pm added Cordlife Group; 6.03pm check; 5.40pm updated Action for AIDS; 12.13pm updated Maybank Singapore; 9.10am updated NHG Health (found late); 12.35am added Thomson Medical. 5.31pm added Singapore Counselling Centre (LinkedIn post). 6.08pm check (no new disclosures). 9.08pm check (no new disclosures; LinkedIn wrap-up post: NRIC authentication rule). 2 Jan 8.24am check (morning tip post: scams that reuse stolen data); 9.08am check (morning tip post: keeping a backup way to pay). 2 Jan 11.29am added PEM Confinement Nanny Agency (disclosed 1 Jan; found late) (LinkedIn post drafted); 12.14pm check (no new disclosures); 1pm layout change to newest first; 5.30pm updated Plaud (approved 5.33pm); 6.03pm check (no new disclosures); 9.08pm check (no new disclosures; LinkedIn wrap-up post: report ransom demands, do not pay); 11.42pm added SimplyGo (PRIORITY; LinkedIn post drafted, awaiting approval).
- **Checked, not added:** Simba (breach reported 28 Sep, before the tracker's start), Income Insurance via DataPost (May 2025) and the traffic police data leak via Toppan Next (Jul 2025), insurers named only as clients of Alliance Medinet (covered by that entry), Bee Cheng Hiang, PDPC undertakings by Stepup (Sup), Meinhardt, Megachem, Noel Gifts and the Singapore Teachers' Co-operative Society (all published before 24 Oct), Harvey Norman, Bolttech, HappyDot, Binance, Ng Teng Fong General Hospital, Standard Chartered, X Star Financial Services, Visa Asia-Pacific, Singapore Land Authority / IBM cloud, Koh Brothers, Boustead Singapore, IHH's Penang hospitals, Lending Bee (named only in a Straits Times report linking it to the same data seller; no company statement or separate report found), Prudential Singapore and MSIG Singapore (listed by fmcybersecurity.com as affected via MHC Medical Network; no statement or news report found), a JETRO survey data leak (no Singapore-specific impact found), Zoho, Blackboard and other global incidents without confirmed Singapore impact, and ransomware leak-site claims without confirmation.
- Edition: [`editions/Singapore Cyber Incidents 2 Jan 2027.pdf`](editions/Singapore%20Cyber%20Incidents%202%20Jan%202027.pdf)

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
