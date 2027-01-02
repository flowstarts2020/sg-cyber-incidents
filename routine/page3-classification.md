# Page 3 classification rules

How every organisation on the tracker is placed on page 3, "Affected, by sector". The data lives in `build/gen.py` (`ORGS` and `ZONES`). The build stops with an error if an organisation on pages 1 and 2 has no entry, so no one can be left off the map.

## Two separate dimensions

Sector (what the organisation does) and organisation type (how big it is, or who owns it) are kept apart. An organisation can be a start-up and also a financial services firm; mixing the two into one list would force awkward choices or double counting.

## 1. Sector (one per organisation)

| Key | Sector | Who goes here |
|---|---|---|
| `hc` | Healthcare & care | Hospitals, clinics, healthcare clusters, telemedicine, care agencies and care-related social service agencies |
| `fsi` | Financial services | Banks, brokerages, fund managers, payments and remittance, pawnbrokers, personal-finance platforms |
| `tel` | Telcos & media | Mobile and broadband operators (incl. MVNOs), news and media groups |
| `ret` | Retail, F&B & brands | Shops, department stores, consumer brands, food and drink retail and delivery, food courts |
| `avi` | Aviation & transport | Airports, airlines, ground handling, land transport and parking services |
| `dig` | Digital platforms | Online marketplaces, apps and software platforms whose main business is the platform itself |
| `trv` | Travel & hospitality | Travel agencies, booking sites, hotels, hostels and co-living |
| `edu` | Education & NGOs | Schools, universities, youth and community organisations |
| `corp` | Business services | Security, recruitment, law, accounting and other business services firms |
| `gov` | Government | Ministries, the police and other government agencies hit directly (government-built consumer apps such as Parking.sg stay in the sector they serve). Added 30 Dec 2026 for the Singapore Police Force |

Decide by the business the incident hit, not the parent group. Example: Drinkies.sg sits in retail, though Asia Pacific Breweries owns it. Add a new sector only when none of these fits, and say so in the update.

## 2. Organisation type (one per organisation)

| Code | Type | Rule |
|---|---|---|
| `L` | Large enterprise / MNC | Listed on SGX mainboard with substantial operations, a multinational, or a large private or government-linked company |
| `S` | SME | Annual revenue up to S$100M or up to 200 staff (Enterprise Singapore definition) |
| `SU` | Start-up | Venture-backed growth company, whatever its size today (e.g. Nium, Wego) |
| `P` | Public sector | Government agencies, statutory boards, public healthcare clusters, government-built apps |
| `NP` | Non-profit | Charities, social service agencies, not-for-profit hospitals, community organisations |

When a company does not publish its revenue or headcount, estimate from what is public and add it to the `ESTIMATED` list in `gen.py`, which is printed on the page.

## 3. CII flag

Flag an organisation (`1`) only when it is a major operator in one of Singapore's critical information infrastructure (CII) sectors, such as aviation, healthcare, telecoms, media, or banking and finance. This flag marks the sector, not formal designation: which organisations are designated CII owners is not public. Do not describe a flagged organisation as "CII" without that qualifier. If an incident ever reports impact on operational technology (OT), change the page-3 CII panel text, which currently says none has.

## 4. Short labels

Keep labels to about 16 characters; column widths are set per zone in `ZONES`, so widen a column if a label is cut off. Drop "Singapore" where the context makes it obvious (SIA, IKEA, Rolex) and use common short names (AIC, JCU Singapore).

## Current classification (66 organisations)

| Organisation | Sector | Key | Label | Type | CII sector |
|---|---|---|---|---|---|
| NHG Health | Healthcare & care | `hc` | NHG Health | Public sector (`P`) | Yes |
| Alliance Medinet | Healthcare & care | `hc` | Alliance Medinet | SME (`S`) (estimated) |  |
| Fullerton Health | Healthcare & care | `hc` | Fullerton Health | Large enterprise / MNC (`L`) |  |
| Doctor Anywhere | Healthcare & care | `hc` | Doctor Anywhere | Start-up (`SU`) |  |
| Minmed Group | Healthcare & care | `hc` | Minmed | SME (`S`) (estimated) |  |
| Agency for Integrated Care | Healthcare & care | `hc` | AIC | Public sector (`P`) |  |
| Dementia Singapore | Healthcare & care | `hc` | Dementia SG | Non-profit (`NP`) |  |
| Parkway Pantai (IHH) | Healthcare & care | `hc` | Parkway Pantai | Large enterprise / MNC (`L`) |  |
| NTUC Health | Healthcare & care | `hc` | NTUC Health | Non-profit (`NP`) (social enterprise co-operative) |  |
| Thomson Medical | Healthcare & care | `hc` | Thomson Medical | Large enterprise / MNC (`L`) |  |
| Cordlife Group | Healthcare & care | `hc` | Cordlife | SME (`S`) (estimated) |  |
| Singapore Counselling Centre | Healthcare & care | `hc` | SG Counselling | SME (`S`) (estimated; private counselling centre) |  |
| PEM Confinement Nanny Agency | Healthcare & care | `hc` | PEM Confinement | SME (`S`) (estimated) |  |
| MHC Medical Network | Healthcare & care | `hc` | MHC Medical | Large enterprise / MNC (`L`) (estimated) |  |
| Mount Alvernia Hospital | Healthcare & care | `hc` | Mount Alvernia | Non-profit (`NP`) |  |
| Action for AIDS | Healthcare & care | `hc` | Action for AIDS | Non-profit (`NP`) |  |
| UOB-Kay Hian | Financial services | `fsi` | UOB-Kay Hian | Large enterprise / MNC (`L`) | Yes |
| Azalea Investment Mgmt | Financial services | `fsi` | Azalea | Large enterprise / MNC (`L`) |  |
| Moneysmart | Financial services | `fsi` | Moneysmart | Start-up (`SU`) |  |
| Seedly | Financial services | `fsi` | Seedly | Start-up (`SU`) |  |
| Nium (Instarem) | Financial services | `fsi` | Nium (Instarem) | Start-up (`SU`) |  |
| iChange (Intraco) | Financial services | `fsi` | iChange | SME (`S`) (estimated) |  |
| MoneyMax | Financial services | `fsi` | MoneyMax | Large enterprise / MNC (`L`) |  |
| Aspial Lifestyle | Financial services | `fsi` | Aspial Lifestyle | Large enterprise / MNC (`L`) |  |
| Maybank Singapore | Financial services | `fsi` | Maybank SG | Large enterprise / MNC (`L`) | Yes |
| DCS Card Centre | Financial services | `fsi` | DCS Card Centre | SME (`S`) (estimated) |  |
| Endowus | Financial services | `fsi` | Endowus | Start-up (`SU`) |  |
| M1 | Telcos & media | `tel` | M1 | Large enterprise / MNC (`L`) | Yes |
| MyRepublic | Telcos & media | `tel` | MyRepublic | Large enterprise / MNC (`L`) (estimated) | Yes |
| Zero1 | Telcos & media | `tel` | Zero1 | SME (`S`) (estimated) |  |
| SPH Media | Telcos & media | `tel` | SPH Media | Large enterprise / MNC (`L`) | Yes |
| Our Second Nature | Retail, F&B & brands | `ret` | Our Second Nature | SME (`S`) |  |
| Koufu (EAT app) | Retail, F&B & brands | `ret` | Koufu | Large enterprise / MNC (`L`) |  |
| Swee Lee | Retail, F&B & brands | `ret` | Swee Lee | SME (`S`) |  |
| Robinsons | Retail, F&B & brands | `ret` | Robinsons | Large enterprise / MNC (`L`) |  |
| Drinkies.sg | Retail, F&B & brands | `ret` | Drinkies.sg | Large enterprise / MNC (`L`) |  |
| Beyond The Vines | Retail, F&B & brands | `ret` | Beyond The Vines | SME (`S`) |  |
| Angra Wine & Spirit | Retail, F&B & brands | `ret` | Angra Wine | SME (`S`) |  |
| IKEA Singapore | Retail, F&B & brands | `ret` | IKEA | Large enterprise / MNC (`L`) |  |
| Rolex Singapore | Retail, F&B & brands | `ret` | Rolex | Large enterprise / MNC (`L`) |  |
| Singapore Pools | Retail, F&B & brands (consumer lottery and betting) | `ret` | Singapore Pools | Public sector (`P`) (owned by the Tote Board, a statutory board) |  |
| Courts | Retail, F&B & brands | `ret` | Courts | Large enterprise / MNC (`L`) |  |
| Singapore Airlines | Aviation & transport | `avi` | SIA | Large enterprise / MNC (`L`) | Yes |
| SATS | Aviation & transport | `avi` | SATS | Large enterprise / MNC (`L`) | Yes |
| Changi Airport Group | Aviation & transport | `avi` | Changi Airport | Large enterprise / MNC (`L`) | Yes |
| Parking.sg | Aviation & transport | `avi` | Parking.sg | Public sector (`P`) |  |
| SimplyGo | Aviation & transport | `avi` | SimplyGo | Public sector (`P`) (LTA subsidiary; public transport fare system) | Yes (land transport) |
| Atlas Kitchen | Digital platforms | `dig` | Atlas Kitchen | Start-up (`SU`) |  |
| Sgcarmart / MyCarForum | Digital platforms | `dig` | Sgcarmart | Start-up (`SU`) |  |
| CapitaStar (CapitaLand) | Digital platforms | `dig` | CapitaStar | Large enterprise / MNC (`L`) |  |
| Pick! Network | Digital platforms | `dig` | Pick! Network | Public sector (`P`) (IMDA subsidiary; parcel locker network platform shared by delivery companies) |  |
| Toku | Digital platforms | `dig` | Toku | SME (`S`) (SGX Catalist-listed; revenue about US$32M in FY2024, from its IPO materials) |  |
| Plaud | Digital platforms | `dig` | Plaud | Start-up (`SU`) (venture-backed AI note-taking company; Asia-Pacific HQ in Singapore) |  |
| The Assembly Place | Travel & hospitality | `trv` | Assembly Place | SME (`S`) (estimated) |  |
| Chan Brothers | Travel & hospitality | `trv` | Chan Brothers | Large enterprise / MNC (`L`) (estimated) |  |
| CTC Travel | Travel & hospitality | `trv` | CTC Travel | Large enterprise / MNC (`L`) (estimated) |  |
| Wego | Travel & hospitality | `trv` | Wego | Start-up (`SU`) |  |
| Secura Group | Business services | `corp` | Secura Group | SME (`S`) (estimated) |  |
| GMP Recruitment Services | Business services | `corp` | GMP Recruitment | SME (`S`) (estimated) |  |
| Advancer Global | Business services | `corp` | Advancer Global | SME (`S`) (estimated) |  |
| KLP LLP | Business services | `corp` | KLP LLP | SME (`S`) (estimated) |  |
| Rajah & Tann Singapore | Business services | `corp` | Rajah & Tann | Large enterprise / MNC (`L`) |  |
| Singapore Police Force | Government | `gov` | Police (SPF) | Public sector (`P`) | Yes |
| YMCA | Education & NGOs | `edu` | YMCA | Non-profit (`NP`) |  |
| NTUC LearningHub | Education & NGOs | `edu` | NTUC LearningHub | Large enterprise / MNC (`L`) (estimated) |  |
| James Cook University | Education & NGOs | `edu` | JCU Singapore | Large enterprise / MNC (`L`) (estimated) |  |

Estimated sizes: Alliance Medinet, Minmed, iChange, Zero1, The Assembly Place, Secura Group, MyRepublic, Chan Brothers, JCU Singapore, DCS Card Centre, GMP Recruitment, NTUC LearningHub, CTC Travel, Advancer Global, KLP LLP and PEM Confinement.
