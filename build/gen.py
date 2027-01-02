#!/usr/bin/env python3
"""Generate the two infographic pages as HTML."""
import html, pathlib

OUT = pathlib.Path(__file__).parent

ICONS = {
 "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2" />',
 "bank": '<path d="M3 21h18M5 18v-7M9.5 18v-7M14.5 18v-7M19 18v-7M2 9l10-6 10 6z" />',
 "phone": '<rect x="6" y="2" width="12" height="20" rx="2"/><path d="M11 18h2"/>',
 "house": '<path d="M3 11l9-8 9 8v10H3z"/><path d="M10 21v-6h4v6"/>',
 "card": '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4"/>',
 "fork": '<path d="M7 2v8M4 2v5a3 3 0 0 0 6 0V2M7 10v12M17 2c-2 2-3 5-3 8h3v12"/>',
 "plane": '<path d="M2 14l20-7-3 3-8 2 4 8-3 1-5-7-4 1z"/>',
 "cap": '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>',
 "car": '<path d="M5 17h14v-5l-2-5H7l-2 5z"/><circle cx="8" cy="17" r="2"/><circle cx="16" cy="17" r="2"/>',
 "music": '<path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/>',
 "case": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V4h6v3"/>',
 "bag": '<path d="M5 8h14l-1 13H6z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',
 "park": '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M9 17V7h4a3 3 0 0 1 0 6H9"/>',
 "gem": '<path d="M6 3h12l4 6-10 12L2 9z"/><path d="M2 9h20M10 3l-2 6 4 12 4-12-2-6"/>',
 "shirt": '<path d="M8 3l-5 3 2 4 2-1v12h10V9l2 1 2-4-5-3a4 4 0 0 1-8 0z"/>',
 "chat": '<path d="M21 12a8 8 0 0 1-12 7l-5 1 1-4a8 8 0 1 1 16-4z"/>',
 "wallet": '<path d="M3 7h16a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M3 7l12-4v4M16 13h2"/>',
 "sofa": '<path d="M4 11V8a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v3"/><path d="M2 12a2 2 0 0 1 4 0v2h12v-2a2 2 0 0 1 4 0v5H2z"/><path d="M5 17v2M19 17v2"/>',
 "watch": '<circle cx="12" cy="12" r="6"/><path d="M12 9v3l2 1M9 6l1-4h4l1 4M9 18l1 4h4l1-4"/>',
 "glass": '<path d="M7 3h10l-1 9a4 4 0 0 1-8 0z"/><path d="M12 16v5M8 21h8"/>',
 "shield": '<path d="M12 2l8 3v6c0 5-3.5 9-8 11-4.5-2-8-6-8-11V5z"/><path d="M9 12l2 2 4-4"/>',
 "health": '<rect x="3" y="3" width="18" height="18" rx="4"/><path d="M12 7v10M7 12h10"/>',
 "star": '<path d="M12 2l3 6.5 7 .8-5.2 4.8 1.5 7L12 17.5 5.7 21l1.5-7L2 9.3l7-.8z"/>',
}
def icon(k):
    return f'<svg viewBox="0 0 24 24" class="ic">{ICONS[k]}</svg>'

ST = {
 "red": ("!", "Confirmed unauthorised access"),
 "yel": ("!", "Confirmed / exfiltrated data"),
 "blu": ("i", "Still under investigation"),
}
def pill(s):
    sym, txt = ST[s]
    return f'<span class="pill {s}"><b>{sym}</b>{txt}</span>'

# name, sector, date, colour, icon, big, unit, status, desc, new, highlight
DEC = [
 ("Azalea Investment Mgmt","Private equity investment","01 DEC","g-green","chart","~87,000","investors &amp; bondholders","yel","Names, emails, contact details, NRIC and passport numbers accessed without authorisation.",0,0),
 ("UOB-Kay Hian","Brokerage","03 DEC","g-green","bank","~95,000","clients","yel","Count raised from ~85,000 on 22 Dec after review of its account opening service. NRIC/FIN, passport, contact, trading account and employment details. MAS said assets were safe; no unauthorised transactions found.",0,0),
 ("Zero1","Telecommunications operator","03 DEC","g-purple","phone",None,None,"yel","Breach detected 25 Nov. Subscribers' names, NRIC, contact details and residential addresses compromised.",0,0),
 ("The Assembly Place","Co-living operator","04 DEC","g-slate","house",None,None,"red","Unauthorised third-party access to its Campus student hostel website. No highly sensitive personal data reported.",0,0),
 ("Secura Group","Security services (SGX Catalist-listed)","04 DEC","g-slate","shield","1,506","shareholders","yel","Former scrutineering provider Reliance Advisory Services had its Microsoft 365 accessed; documents incl. a 2023 shareholder register with names, ID numbers, addresses and shareholdings were extracted and published. Secura's own systems not involved.",0,0),
 ("iChange (Intraco)","Electronic payment services","06 DEC","g-green","card","Impact under investigation",None,"blu","Unauthorised server access disrupted online services, later partly restored. Whether customer data was accessed is not yet established.",0,0),
 ("Atlas Kitchen","F&amp;B operations platform","09 DEC","g-orange","fork","340,000","diners","yel","Order records compromised across 74 merchant accounts using the platform.",0,0),
 ("Changi Airport Group","Aviation &amp; air cargo hub","10 DEC","g-blue","plane","1.7M","passengers","yel","Cloud support environment breached; flight-booking data incl. passport information exfiltrated. Airport operations unaffected.",0,1),
 ("James Cook University","Private education (SG campus)","10 DEC","g-pink","cap",None,None,"yel","Current and former students' contact, residential and identification details exposed from Singapore systems.",0,0),
 ("Sgcarmart / MyCarForum","Online automotive platform","13 DEC","g-teal","car",None,None,"red","Shared membership records: names, email, mobile, date of birth, address and vehicle registration possibly accessed. Passwords reset.",0,0),
 ("Parking.sg","Government parking app (Open Government Products)","14 DEC","g-slate","park","47,800+","parking records","yel","Accessed on 12 Dec via a misconfigured third-party login service: licence plates, parking locations, times and amounts paid. No names, NRIC or card data.",0,0),
 ("Koufu (EAT app)","F&amp;B / food court operator","15 DEC","g-orange","fork",None,None,"blu","Archived backup at a former IT vendor accessed: names, email, mobile, encrypted passwords up to Apr 2022. No card details. Occurred May 2026.",0,0),
 ("Swee Lee","Music instruments retailer","16 DEC","g-purple","music",None,None,"yel","Service provider confirmed on 13 Dec that customers' names, emails and/or phone numbers were downloaded. No payment data or passwords affected.",0,0),
 ("Chan Brothers","Travel agency (incl. Chan's World Holidays)","16 DEC","g-blue","case","~80,000","customers","yel","Third-party server supporting booking systems accessed on 10 Dec: passport details, emails and contact numbers. No card or bank data.",0,0),
 ("Robinsons","Department store (Yotpo loyalty platform)","17 DEC","g-rose","bag",None,None,"yel","Yotpo confirmed on 13 Dec that a third party downloaded merchant data: names, emails, mobile numbers and order details. No payment data held.",0,0),
 ("Drinkies.sg","Online drinks delivery (Asia Pacific Breweries)","18 DEC","g-orange","glass","~38,000","customers","red","Cloud storage accessed, flagged by internal alert on 4 Dec. Names, partial NRIC, contact details and transaction records; download not ruled out.",0,0),
 ("MyRepublic","Telecommunications operator (via a third-party support system)","18 DEC","g-purple","phone","18,450+","broadband customers","yel","Vendor-run customer support system accessed on 14 Dec: names, NRIC/FIN, phone and email of past and present mobile customers; under 20 uploaded documents leaked. Update (28 Dec): the vendor also held old records of 18,450 broadband-only customers (names, emails, phones; NRIC for 4). Mobile count not given. No payment data or passwords.",0,0),
 ("MoneyMax","Pawnbroker (SGX-listed)","18 DEC","g-green","gem",None,None,"blu","Unauthorised access on certain servers detected 16 Dec; servers isolated. Still establishing whether personal data stored on them was accessed.",0,0),
 ("Beyond The Vines","Fashion brand (Yotpo loyalty platform)","18 DEC","g-rose","shirt",None,None,"yel","Alerted by Yotpo on 11 Dec: customer emails and, where held, names, phone numbers and order details compromised. Own website, stores and systems not affected.",0,0),
 ("Angra Wine &amp; Spirit","Wine &amp; spirits wholesaler","18 DEC","g-slate","chat",None,None,"red","Company WhatsApp account taken over and used to send customers a message with a ZIP file. Account since recovered; customer data impact not stated.",0,0),
 ("Nium (Instarem)","Cross-border payments (fintech)","18 DEC","g-green","card",None,None,"blu","\"Irregular activity\" detected 2 Dec, later linked to a cybersecurity incident; platform taken offline. Consumer business and Amaze card to close 31 Jan 2027. Company says no customer funds or personal data compromised.",0,0),
 ("Seedly","Personal finance platform","18 DEC","g-green","wallet",None,None,"yel","Unauthorised access found 15 Dec. Personal data, plus linked account balances, transactions, account numbers and masked card numbers for former expense-tracker users. No passwords.",0,0),
 ("IKEA Singapore","Home furnishing retailer (Yotpo reviews platform)","20 DEC","g-blue","sofa",None,None,"yel","Notified by Yotpo on 14 Dec: reviewers' first names and surname initial, emails, country, reviews, ratings, order numbers and dates downloaded. No payment data or passwords.",0,0),
 ("Rolex Singapore","Luxury watchmaker (Singapore customers)","20 DEC","g-slate","watch",None,None,"yel","Emailed customers on 20 Dec: a third party accessed systems run by its Swiss head office in early Dec and exported data incl. names, phones, emails and partial ID numbers. No passwords or bank details.",0,0),
 ("Aspial Lifestyle","Pawnbroking &amp; jewellery (Maxi-Cash, Lee Hwa, Goldheart)","21 DEC","g-green","gem",None,None,"yel","Irregularities around 12 Dec pointed to unauthorised access to IT systems; findings on 17 Dec confirmed app-related and app user information was extracted. Whether customers' personal data was included is still being established.",0,0),
 ("CapitaStar (CapitaLand)","Mall &amp; workspace rewards app","22 DEC","g-teal","star",None,None,"red","Unauthorised app access found 20 Dec; app taken offline 21 Dec, members emailed 22 Dec. Names, emails and mobile numbers accessed; eCapitaVouchers redeemed from some accounts, balances being restored. No card data or credentials affected.",0,0),
 ("NHG Health","Public healthcare cluster (with Synapxe)","24 DEC","g-pink","health","~1.1M","people","red","CRM system accessed on three occasions in Aug&ndash;Sep via an Internet-facing feedback survey app, using a misused session key; found 22 Dec. Names, contact details, NRIC, age and chronic disease admin codes. Update of 30 Dec: ~246,000 of them also had Healthier SG data accessed (screening results, vaccinations, health goals). Clinical records not accessed.",0,0),
 ("Mount Alvernia Hospital","Private hospital","26 DEC","g-pink","health","~12,300","patients","red","Unauthorised access to an online services portal found 24 Dec; first disclosed 26 Dec. Names, phone numbers, encrypted NRIC and dates of birth possibly accessed. No evidence medical records or financial data were accessed; patient care unaffected. CSA, PDPC, police and MOH notified.",0,0),
 ("Wego","Travel booking platform (hotel bookings)","27 DEC","g-blue","case",None,None,"red","Emailed customers that a flaw in its hotel booking system was exploited on 22 Dec to view booking records: contact and guest names, emails, phones, nationality, hotel and stay dates and last four card digits. Flaw fixed; no passwords or full card numbers.",0,0),
 ("Maybank Singapore","Bank (Maybank2u SG Web banking)","27 DEC","g-green","bank","~1,160","customers","red","Unusual activity on Web banking detected 24 Dec; access suspended. 138 customers had unauthorised transfers totalling S$227,000. MAS and CSA (30 Dec): weaknesses in its consumer internet banking authentication let the attacker start transactions and bypass second-factor authentication; checks at other key banks found no similar flaws. Weaknesses fixed and being tested before consumer internet banking resumes. Customers reimbursed; affected users must reset credentials at a branch.",0,0),
 ("CTC Travel","Travel agency (company WhatsApp account)","27 DEC","g-blue","chat",None,None,"red","Warned on Facebook on 27 Dec that spam WhatsApp messages titled &ldquo;Travel Agency Latest Deals&rdquo; with possibly malicious files were sent from its WhatsApp number; filed a police report over the suspected hijacking. Customer data impact not stated.",0,0),
 ("Endowus","Digital wealth platform (via vendor Nightfall)","29 DEC","g-green","wallet",None,None,"yel","An unauthorised party used the access of vendor Nightfall to download files from internal document storage on 24 Dec. Names, emails, broker account numbers, amounts invested or deposited, residency status, funding sources and account status. No access to client accounts, investments or cash found; no passwords or OTPs in the files.",0,0),
 ("NTUC LearningHub","Training provider (via a third-party provider)","29 DEC","g-pink","cap",None,None,"blu","A letter to learners says a third-party provider&rsquo;s employee account was accessed without authorisation and copies of database backups, logs and support documents may have been taken: learners&rsquo; names and course details. LearningHub&rsquo;s own systems not involved. Confirmed it reported the incident to PDPC; investigating.",0,0),
 ("Parkway Pantai (IHH)","Private hospitals (Gleneagles, Mount Elizabeth, Novena, Parkway East)","29 DEC","g-pink","health",None,None,"red","A security review found unauthorised access to some group websites. Information submitted through website contact and feedback forms involved. Online booking, enquiry and feedback services down since 25 Dec; clinical operations and patient care continue. Authorities and affected people notified.",0,0),
 ("Singapore Pools","Lottery &amp; betting operator (owned by the Tote Board)","29 DEC","g-rose","card","~494,000","people","yel","Customer identity-verification system (branch and video-call sign-ups) accessed; found 26 Dec. Names, ID numbers, addresses, dates of birth and nationalities, plus ~500 verification documents. Singpass users unaffected; no evidence betting accounts, passwords or balances were compromised. Customers to be emailed 30 Dec.",0,0),
 ("Action for AIDS","HIV &amp; STI testing charity (Anonymous Testing Service)","29 DEC","g-pink","health","Number affected not established",None,"blu","A ransom email on 28 Dec claimed client data was taken from its testing registration system. Update (31 Dec): about 2,100 clients have potentially identifiable data (mobile numbers or emails) in that system, with HIV and STI test results and sexual health details; names and NRIC are not collected. Number actually affected not established. Police report lodged; CDA notified; contact collection paused.",0,0),
 ("Advancer Global","Staffing &amp; facilities management (SGX-listed)","29 DEC","g-slate","case","~8,000","individuals","red","An unauthorised third party accessed its enterprise resource planning, facilities management dashboard and time management systems; detected 26 Dec. Names, personal identification, contact and bank details of employees and customers may be affected. Operations not significantly affected; accounting and financial reporting systems unaffected. Police and PDPC notified.",0,0),
 ("NTUC Health","Eldercare &amp; nursing homes (social enterprise)","30 DEC","g-pink","health","~4,000","profiles","red","Unauthorised access to the visitor management system used for site access and registration at six nursing homes (with co-located day rehab and senior care centres); aware since 18 Dec. Names, NRIC, phone numbers and dates of birth of clients, visitors and staff may be exposed. System separate from care systems; no clinical, medical or financial records held. Self-registration portal offline; MOH, CSA and PDPC notified.",0,0),
 ("Singapore Police Force","Police e-services EDDIES &amp; SONAR (via system vendor)","30 DEC","g-slate","shield","200+","people","red","A vendor&rsquo;s misconfiguration let unauthorised parties access two police e-services; detected 26 Dec after an unusually high volume of requests. EDDIES (accessed 5 Oct and 3, 25 and 26 Dec): names, NRIC/FIN, dates of birth, driving licence details and driving records. SONAR (25&ndash;26 Dec): names, dates of birth, NRIC, emails and company addresses. Flaw fixed; affected people contacted by email and SMS.",0,0),
 ("Thomson Medical","Private hospital group (SGX-listed)","30 DEC","g-pink","health",None,None,"blu","Alerted to unauthorised access to its IT systems; disclosed in a statement and SGX filing late on 30 Dec. When it happened, what data was involved and how many people are affected not yet stated. Hospital operations and patient care unaffected. Authorities informed; investigation under way.",0,0),
 ("Cordlife Group","Cord blood &amp; stem cell bank (SGX-listed)","31 DEC","g-pink","health",None,None,"blu","Unauthorised access to one of its business applications, which was shut down and isolated. Laboratory, finance and sample storage systems do not appear affected; whether data was compromised is under investigation. The Straits Times (31 Dec): data said to be Cordlife&rsquo;s was offered for sale online on 27 Dec by the seller linked to the Action for AIDS listing; the seller&rsquo;s claims are unverified.",0,0),
 ("MHC Medical Network","Healthcare benefits administrator (for Income Insurance)","31 DEC","g-pink","health",None,None,"red","Unauthorised access to some administrative applications used to manage members&rsquo; healthcare benefits, found and contained on 24 Dec. Income Insurance says policyholders&rsquo; names, NRIC, contacts, bank account numbers, claims, diagnoses and clinic names may be exposed; its own systems were not compromised. PDPC notified.",0,0),
 ("Pick! Network","Parcel locker network (IMDA subsidiary)","31 DEC","g-teal","bag","274","records","red","Unauthorised access to its integration system, detected by its systems operation vendor on 28 Dec: 224 parcel transaction records and 50 driver records, with mobile numbers and emails. No payment details or other personal data exposed. Portal disabled; PDPC informed; investigating with IMDA.",0,0),
 ("Toku","Customer experience platform (SGX Catalist-listed)","31 DEC","g-teal","chat",None,None,"yel","Unauthorised access to some group systems, which began on 30 Dec: servers running an older version of its contact centre platform and a cloud account. Personal data and system credentials were copied. Two customers known so far to be affected have been notified. Several servers taken offline and exposed credentials being replaced; investigation with its cloud provider at an early stage.",0,0),
 ("Plaud","AI note-taking platform (Asia-Pacific HQ in Singapore)","31 DEC","g-teal","chat",None,None,"red","Found potential unauthorised activity in a limited part of its AWS cloud storage on 15 Dec; recordings, transcriptions and AI summaries of some customers were accessed. Access shut down and remediated; law enforcement notified and independent experts engaged. No evidence the data has been misused. Affected customers being told by email from 31 Dec; devices and operations unaffected.",0,0),
]

JAN = [
 ("Singapore Counselling Centre","Counselling &amp; mental health services","01 JAN","g-pink","health","~8,700","clients","yel","An unauthorised party accessed Mindlistic, the third-party platform it uses for client registration and appointment booking, on 28 Dec; found the next day. Data was offered for sale on a dark web forum on 29 Dec with a US$50,000 ransom demand, which it did not pay, on police and CSA advice. Mostly emails; for 877 clients also names, phone numbers, birth dates, counselling profiles and appointment records; for 780, registration forms or counselling session records. Platform taken offline; core IT system unaffected; clients notified 1 Jan.",0,0),
 ("SimplyGo","Public transport fare cards &amp; ticketing (LTA subsidiary)","02 JAN","g-blue","card","~12,600","NSF photos","red","Two separate incidents. Found 30 Dec: an unauthorised party accessed 10 customer accounts and tried to make transactions, which safeguards blocked; no funds lost; bank and card details masked. App suspended, restored 31 Dec, 11.30am. Found 31 Dec: about 12,600 photos of NSF concession cardholders (born 2006&ndash;2008) accessed through the concession card portal&rsquo;s photo preview between Sep and Nov; names, NRIC and payment details not accessed. Preview removed; authorities informed; investigating with LTA.",1,0),
 ("PEM Confinement Nanny Agency","Confinement nanny &amp; domestic helper agency","01 JAN","g-pink","health",None,None,"yel","Emailed clients on 1 Jan that hackers had broken into its database and stolen client data. Data possibly involved: names, emails, phone numbers, NRIC numbers, home addresses and expected due dates. Bank account details not leaked; nanny and helper bookings unaffected. Police and PDPC notified; affected systems strengthened.",0,0),
]

def card(c):
    name, sec, date, col, ic, big, unit, st, desc, new, hi = c
    newb = '<span class="new">NEW</span>' if new else ''
    if big is None:
        num = '<div class="nd">Number not disclosed</div>'
    elif unit is None:
        num = f'<div class="nd">{big}</div>'
    else:
        cls = "big red" if hi else "big"
        ucls = "unit blk" if len(unit) > 14 else "unit"
        num = f'<div class="{cls}">{big} <span class="{ucls}">{unit}</span></div>'
    return f'''<div class="card{' hi' if hi else ''}">
  <div class="ch {col}">{icon(ic)}<div class="cht"><div class="nm">{name.upper()} {newb}</div><div class="sec">{sec}</div></div><span class="date">{date}</span></div>
  <div class="cb">{num}{pill(st)}<p>{desc}</p></div></div>'''

OCTNOV = [
 ("24 OCT","Alliance Medinet","110K","red","Healthcare (Alliance Healthcare)","Membership database: names, personal ID, contact and policy details potentially exposed."),
 ("26 OCT","DCS Card Centre","22K","yel","Credit &amp; charge card issuer","Disclosed via PDPC undertaking. Card system APIs left exposed were exploited on 19 Feb: names, ID/passport numbers, contacts, birth dates; for some, income and full card numbers (no CVV).",0),
 ("26 OCT","Courts","947K","red","Electronics &amp; furniture retailer","Disclosed via PDPC decision. Ransomware in Sep 2022 entered via unpatched disaster recovery servers and encrypted 20 servers. Names, ID numbers, addresses and phone numbers of 941,513 customers, plus data of 5,459 staff, at risk; no evidence of exfiltration. Fined S$178,000.",0),
 ("26 OCT","KLP LLP","607K","red","Audit &amp; accounting firm","Disclosed via PDPC decision. Ransomware encrypted files on 18 Jan 2024, entering through a former employee&rsquo;s VPN account reactivated by mistake. Names, NRIC, passport and financial data of ~606,619 people at risk. Fined S$17,500.",0),
 ("03 NOV","Moneysmart",None,"yel","Personal finance portal","Internal IT systems breached; Singapore and Hong Kong customers' data impacted."),
 ("04 NOV","Singapore Airlines","46K","yel","Aviation","Third-party access to Amadeus platform exposed booking records; SIA's own systems not compromised."),
 ("06 NOV","Doctor Anywhere",None,"yel","Telemedicine","Unknown third party leaked customers' personal data; no clinical records affected."),
 ("06 NOV","M1",None,"yel","Telecommunications","Discovered 30 Oct: names, ID card, contact details and addresses leaked; no card details."),
 ("09 NOV","Fullerton Health","140K","yel","Healthcare","Migrant worker Primary Care Plan server: work pass holder records compromised."),
 ("10 NOV","SATS",None,"red","Air cargo &amp; inflight catering","Tappee meal-ordering app breached at third-party vendor; SATS infrastructure not compromised."),
 ("10 NOV","SPH Media",None,"yel","Media &amp; publishing","Five systems attacked, 9% of database affected: mostly emails, some names and addresses."),
 ("11 NOV","Dementia Singapore",None,"red","Social service agency","CARA SG app: names, emails, phone numbers and membership IDs potentially exposed."),
 ("11 NOV","Minmed Group",None,"red","Healthcare","Teleconsultation and health screening systems hit; clinical records unaffected."),
 ("12 NOV","Agency for Integrated Care","4K+","yel","Aged care agency","Advance Care Planning system: data of public health and community care staff exposed."),
 ("13 NOV","Our Second Nature",None,"yel","Apparel retailer","Backend sales records system breached; customer data exposed, no card details."),
 ("21 NOV","YMCA","13K+","yel","Youth for Causes portal","Participants' names, dates of birth, contacts and schools affected."),
 ("25 NOV","GMP Recruitment Services",None,"yel","Recruitment agency","Disclosed via PDPC undertaking. Ransomware encrypted, and likely exfiltrated, personal data on its server. Count not stated in public summary.",0),
 ("25 NOV","Rajah &amp; Tann Singapore","144K","yel","Law firm","Disclosed via PDPC decision. In Jul 2023 an attacker used a compromised login from an overseas member firm and took files; monitoring alerts were dismissed for three days. NRIC/passport, contact, bank, salary and insurance data of up to 143,756 people. Fined S$247,000.",0),
]

def row(r):
    d, n, cnt, st, sec, desc = r[:6]; new = r[6] if len(r) > 6 else 0
    c = f' <span class="cnt {st}">{cnt}</span>' if cnt else ''
    nb = ' <span class="new sm">NEW</span>' if new else ''
    return f'<div class="row {st}"><div class="rd">{d}</div><div><div class="rn">{n}{c}{nb}</div><div class="rs">{sec}</div><p>{desc}</p></div></div>'

BARS = [("Changi Airport Group",1700),("NHG Health",1100),("Courts",946.972),("KLP LLP",606.619),("Singapore Pools",494),("Atlas Kitchen",340),("Rajah &amp; Tann",143.756),("Fullerton Health",140),("Alliance Medinet",110),
        ("UOB-Kay Hian",95),("Azalea Investment",87),("Chan Brothers",80),("Parking.sg",47.8),("Singapore Airlines",46),
        ("Drinkies.sg",38),("DCS Card Centre",22.076),("MyRepublic",18.45),("YMCA",13),("SimplyGo",12.6),("Mount Alvernia Hospital",12.3),("Advancer Global",8),("NTUC Health",4),("Agency for Integrated Care",4),("Maybank Singapore",1.16),("Secura Group",1.506),("Singapore Counselling Centre",8.719),("Pick! Network",0.274),("Singapore Police Force",0.2)]
def fmt(k): return f"{k/1000:.1f}M" if k>=1000 else (f"{k:.1f}K" if k<10 and k!=int(k) else f"{round(k)}K")
NEWB={"SimplyGo"}
def bars():
    out=[]
    for n,k in BARS:
        w = max(k/1700*100, 0.35)
        cls = "bar top" if k==1700 else ("bar newbar" if n in NEWB else "bar")
        tag = ' <span class="new sm">NEW</span>' if n in NEWB else ''
        out.append(f'<div class="br"><div class="bl">{n}{tag}</div><div class="bt"><div class="{cls}" style="width:{w}%"></div></div><div class="bv">{fmt(k)}</div></div>')
    return "\n".join(out)

total = sum(k for _,k in BARS)
assert 6000 < total < 6100, total

LEGEND = f'''<div class="legend"><div><span class="dot red">!</span>Confirmed<br>unauthorised access</div>
<div><span class="dot yel">!</span>Confirmed /<br>exfiltrated data</div><div><span class="dot blu">i</span>Still under investigation<br>data impact</div></div>'''

FOOT = '''<p class="foot">Based on public disclosures as at 2 Jan 2027, 11.42pm SGT. Updated 2 Jan 2027, 11.42pm: SimplyGo (media statement of 2 Jan on two separate incidents: unauthorised access to 10 customer accounts found 30 Dec, with attempted transactions blocked, no funds lost and the app suspended until 31 Dec, 11.30am; and about 12,600 photos of NSF concession cardholders born 2006&ndash;2008 accessed through the concession card portal&rsquo;s photo preview between September and November, found 31 Dec; names, NRIC and payment details not accessed; authorities informed; investigating with LTA) added from CNA&rsquo;s report of 2 Jan, as republished by Head Topics and Red Hot Singapore. 9.08pm: no new disclosures since PEM Confinement Nanny Agency. 5.30pm: Plaud update (reported 1 Jan; found late; the files accessed were recordings, transcriptions and AI summaries of some customers; no count given) from CNA&rsquo;s report of 1 Jan, as listed by databreaches.news, and Plaud&rsquo;s website notice as reported by The Verge. 12.14pm: no new disclosures since PEM Confinement Nanny Agency. 11.29am: added late PEM Confinement Nanny Agency (disclosed 1 Jan; found late; client email of 1 Jan saying hackers had broken into its database and stolen client data, possibly names, emails, phone numbers, NRIC numbers, home addresses and expected due dates; bank account details not leaked; bookings unaffected; police and PDPC notified; no count given) from Lianhe Zaobao&rsquo;s report of 1 Jan, as republished by xinjiapo.news; lead from the sgbreaches.com incident list. 9.08am: no new disclosures since Singapore Counselling Centre. 1 Jan 2027, 5.31pm: Singapore Counselling Centre (website statement and reply to The Straits Times on unauthorised access on 28 Dec to Mindlistic, its third-party registration and booking platform; data offered for sale on a dark web forum on 29 Dec with a US$50,000 ransom demand, not paid; about 8,700 clients; clients notified 1 Jan) added from The Straits Times report of 1 Jan, as republished by Yahoo News Singapore. 12.04pm: added late Plaud (disclosed 31 Dec; found late; website notice of 31 Dec on potential unauthorised activity in a limited part of its AWS cloud storage, found 15 Dec; files of some customers affected; no count given) from The Straits Times report of 1 Jan, as republished by Yahoo News Singapore. 11.31am: no new disclosures since Toku. 9.12am: Toku (SGX filing of 31 Dec on unauthorised access to servers running an older version of its contact centre platform and a cloud account, which began 30 Dec; personal data and system credentials copied; two customers known so far to be affected) added from that filing as reported by TipRanks; lead from the fmcybersecurity.com Singapore attack list. 31 Dec, 11.49pm: Pick! Network (statement of 31 Dec on unauthorised access to its integration system, detected 28 Dec; 224 parcel transaction records and 50 driver records) added from The Straits Times report of 31 Dec, as republished by Yahoo News Singapore. 9.08pm: no new disclosures since MHC Medical Network. 8.45pm: MyRepublic update (disclosed 28 Dec; found late; 18,450 broadband-only customers&rsquo; records also held by its support-system vendor; NRIC for 4) from Lianhe Zaobao&rsquo;s report of 28 Dec, as cited by The Online Citizen, and MyRepublic&rsquo;s media responses of 29 Dec; MHC Medical Network (notice of 31 Dec on unauthorised access to administrative applications used to manage healthcare benefits, contained 24 Dec; Income Insurance policyholders affected) added from The Straits Times report of 31 Dec on Income Insurance&rsquo;s statement; Cordlife update (data offered for sale online on 27 Dec by the seller linked to the Action for AIDS listing; claims unverified) from The Straits Times report of 31 Dec. 6.48pm: Cordlife Group (SGX filing of 31 Dec on unauthorised access to one of its business applications, which was shut down and isolated; investigation at an early stage; regulators notified) added from that filing on Cordlife&rsquo;s investor relations site. 6.03pm: no new disclosures since Thomson Medical. 5.40pm: Action for AIDS update (about 2,100 clients have potentially identifiable data, mobile numbers or emails, in the registration system named in the ransom claim; number actually affected not established; still under investigation) from The Straits Times report of 31 Dec, as republished by Yahoo News Singapore, and CNA&rsquo;s report of 31 Dec. 12.13pm: Maybank Singapore update (cause traced to weaknesses in its consumer internet banking authentication that let the attacker bypass second-factor authentication; no similar flaws found at other key banks; weaknesses fixed and being tested; customers reimbursed and asked to reset credentials at a branch) from the MAS and CSA joint media release of 30 Dec, with The Straits Times report of 30 Dec, as republished by Yahoo News Singapore. 9.10am: NHG Health update (disclosed 30 Dec; found late; about 246,000 of the ~1.1 million people affected also had Healthier SG information accessed, such as screening results and vaccination details; clinical records not accessed) from AsiaOne&rsquo;s report of 30 Dec on the NHG Health and Synapxe update. 12.35am: Thomson Medical (statement and SGX filing of 30 Dec on unauthorised access to its IT systems; investigation under way; operations unaffected) added from The Straits Times report of 30 Dec, as republished by Yahoo News Singapore, and its SGX filing as reported by TipRanks. 30 Dec, 11.40pm: Singapore Police Force (statement of 30 Dec on unauthorised access to its EDDIES and SONAR e-services through a system vendor&rsquo;s misconfiguration, detected 26 Dec; more than 200 people) added from The Straits Times report of 30 Dec, as republished by Yahoo News Singapore, and AsiaOne&rsquo;s report of 30 Dec. 9.26pm: added late Courts (disclosed 26 Oct; found late) and KLP LLP (disclosed 26 Oct; found late) from PDPC enforcement decisions published 26 Oct, and Rajah &amp; Tann Singapore (disclosed 25 Nov; found late) from the PDPC decision published 25 Nov; with The Straits Times reports on Courts (3 Nov) and Rajah &amp; Tann (26 Nov, as republished by The Star); leads from the sgbreaches.com incident list. 6.08pm: no new disclosures since NTUC Health. 5.20pm: NTUC Health (Facebook statement of 30 Dec; unauthorised access to the visitor management system at six nursing homes, aware since 18 Dec; ~4,000 profiles; MOH, CSA and PDPC notified) added from AsiaOne&rsquo;s report of 30 Dec and The Business Times report of 30 Dec crediting The Straits Times. 12.08pm: no new disclosures since Advancer Global. 9.09am: added late Advancer Global (SGX filing of 29 Dec; found late; unauthorised access to its ERP, facilities management dashboard and time management systems detected 26 Dec; ~8,000 individuals; police and PDPC notified) from that filing as reported by TipRanks and the Reuters report of 29 Dec; lead from the fmcybersecurity.com Singapore attack list. 29 Dec, 9.20pm: Action for AIDS (statement of 29 Dec on an anonymous ransom email of 28 Dec claiming access to client data from its Anonymous Testing Service and Mobile Testing Service registration system; claim under investigation; police, Communicable Diseases Agency and MOH notified) added from AsiaOne&rsquo;s report of 29 Dec. 7.40pm: Singapore Pools details (customer identity-verification system accessed, detected 26 Dec; ~494,000 people and ~500 verification documents; no evidence betting accounts, passwords or balances compromised) from The Straits Times report of 29 Dec, as republished by Yahoo News Singapore, and The Business Times. 6.45pm: Singapore Pools added. 4pm: added late CTC Travel (disclosed 27 Dec in a Facebook warning; found late; suspected WhatsApp account hijacking, police report filed) from The Straits Times and Lianhe Zaobao reports of 29 Dec. 1.45pm: Parkway Pantai (IHH Healthcare; unauthorised access to some hospital websites found in a security review, online services down since 25 Dec; group CIO statement of 29 Dec) added from The Straits Times and The Business Times reports of 29 Dec. 1.30pm: NTUC LearningHub (letter to learners on a third-party provider incident, first shared online 27 Dec; LearningHub confirmed the incident and its PDPC report to AsiaOne) added from AsiaOne&rsquo;s report of 29 Dec. 11.30am: Endowus (client email of 29 Dec; files downloaded via vendor Nightfall&rsquo;s access on 24 Dec; MAS and PDPC notified) added from The Business Times and CNA reports of 29 Dec. 28 Dec, 10pm: Mount Alvernia Hospital count (~12,300 patients) and status (confirmed unauthorised access to an online services portal; names, phone numbers, encrypted NRIC and dates of birth) from AsiaOne and CNA reports of 28 Dec. 9pm: no new disclosures since Maybank Singapore. Updated 27 Dec 2026, 11.30pm: Maybank Singapore (Web banking incident; unauthorised transfers of S$227,000) added from The Business Times report of 27 Dec. 9pm: added late DCS Card Centre (disclosed 26 Oct; found late) and GMP Recruitment Services (disclosed 25 Nov; found late) from PDPC voluntary undertakings published on those dates, with MediaNama&rsquo;s report of 31 Oct for DCS details; leads from the cyberg7 and sgai.sg breach lists. 27 Dec, 1.30pm: Wego (customer email on a hotel booking system flaw exploited on 22 Dec) added from AsiaOne's report of 27 Dec. 26 Dec: Mount Alvernia Hospital (Facebook statement of 26 Dec on an IT security incident under investigation) added from Straits Times, CNA and Mothership reports of 26 Dec. 25 Dec: no new disclosures; Standard Chartered (online banking suspended 5&ndash;6 Dec after &ldquo;unusual but limited activity&rdquo;) briefly added and then removed, as no breach or data exposure has been confirmed. 24 Dec: NHG Health (joint NHG Health and Synapxe statement of 24 Dec, with Health Minister Ong Ye Kung's Facebook post) added from CNA's live report of 24 Dec. 23 Dec, 9pm: Secura Group (SGX-listed; shareholder register leaked via former scrutineer Reliance Advisory Services, disclosed in its SGX announcement of 4 Dec) added from that filing as reported by TipRanks and the Star Labs SG Incident Monitor (disclosed 4 Dec; found late). 23 Dec, 4pm: CapitaStar (CapitaLand rewards app; members emailed 22 Dec, PDPC notified 22 Dec) added from Straits Times, CNA and Business Times reports of 23 Dec. 22 Dec: UOB-Kay Hian count raised to ~95,000 (from ~85,000) per its 22 Dec SGX filing; Nium (Instarem) entry corrected from its 18 Dec founder note. Rolex Singapore (customer email, 20 Dec) from Lianhe Zaobao and 8world/See Hua, with WatchPro on the wider Rolex breach. Earlier December additions (Parking.sg, Robinsons, Drinkies.sg, MyRepublic, MoneyMax, Beyond The Vines, Angra Wine &amp; Spirit, Nium (Instarem), Seedly, IKEA Singapore, Aspial Lifestyle) from Straits Times, Business Times, AsiaOne, CNA, OGP and SGX disclosures. Oct&ndash;Nov entries and most other December entries from the "Singapore Cyber Incidents Timeline 2026" compiled by Paul Lee (sources: Straits Times, CNA, AsiaOne, Business Times, Lianhe Zaobao, regulatory notices). Dates are disclosure dates, not intrusion dates. The tracker includes incidents first made public through PDPC decisions (DCS Card Centre, Courts, KLP LLP, GMP Recruitment Services, Rajah &amp; Tann Singapore); these took place months or years before disclosure. Figures are organisation-reported estimates; "not disclosed" means no public count stated. Parking.sg (built by Open Government Products) and the Singapore Police Force are public agencies, which the PDPA does not cover; the Public Sector (Governance) Act and the Government&rsquo;s data security rules apply instead.</p>'''


# Newest first: cards and rows are shown latest disclosure date first, whatever order the lists above are in.
# Within the same date, the entry listed last (the most recently added) comes first.
_MON = ["JAN","FEB","MAR","APR","MAY","JUN","JUL","AUG","SEP","OCT","NOV","DEC"]
def _dkey(d):
    day, mon = d.split()
    return (_MON.index(mon), int(day))
def newest_first(items, date_of):
    return sorted(reversed(items), key=lambda x: _dkey(date_of(x)), reverse=True)

CSS = (OUT/"style.css").read_text()

def page(body):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="page">{body}</div></body></html>'

p1 = f'''
<div class="kicker"><span>SINGAPORE</span><i></i><span>24 OCT 2026 &ndash; 2 JAN 2027</span><em></em></div>
<h1><span class="r">66 ORGANISATIONS.</span><br>6.0M+ RECORDS.</h1>
<h2>Ten weeks of disclosed cyber incidents in Singapore.</h2>
<p class="lede">Healthcare, finance and fintech, a card issuer, retailers, law and audit firms, a recruitment agency, telcos, aviation, public transport ticketing, consumer apps, a government app and the police all reported breaches. Changi Airport Group's 1.7 million passenger records and NHG Health's 1.1 million patients and residents make up nearly half of everything quantified.</p>
<div class="stats">
 <div class="stat"><b>66</b><span>organisations disclosed incidents</span></div>
 <div class="stat"><b>6.0M+</b><span>records across the 28 disclosures that gave a count</span></div>
 <div class="stat"><b>16</b><span>healthcare &amp; care organisations hit: six in Oct&ndash;Nov, then NHG Health (24 Dec), Mount Alvernia (26 Dec), Parkway Pantai and Action for AIDS (29 Dec), NTUC Health and Thomson Medical (30 Dec), Cordlife and MHC Medical Network (31 Dec), and Singapore Counselling Centre and PEM Confinement Nanny Agency (1 Jan)</span></div>
 <div class="stat"><b>14</b><span>traced to third-party providers (SIA, SATS, Koufu, Secura, Swee Lee, Chan Brothers, MyRepublic, NTUC LearningHub, Endowus via Nightfall, the Singapore Police Force via its system vendor, Singapore Counselling Centre via Mindlistic, and Robinsons, Beyond The Vines and IKEA via Yotpo)</span></div>
</div>
<div class="sh"><h3>JANUARY 2027</h3><span class="badge">3 incidents</span><em></em></div>
<div class="grid">{''.join(card(c) for c in newest_first(JAN, lambda c: c[2]))}</div>
<div class="sh"><h3>DECEMBER</h3><span class="badge">45 incidents</span><em></em></div>
<div class="grid">{''.join(card(c) for c in newest_first(DEC, lambda c: c[2]))}</div>
{LEGEND}{FOOT}
<div class="pn"><b>1 / 3</b> &middot; Continued: largest counts and October&ndash;November incidents &rarr;</div>
'''

p2 = f'''
<div class="kicker"><span>SINGAPORE</span><i></i><span>24 OCT 2026 &ndash; 2 JAN 2027</span><em></em></div>
<h1 class="h1b"><span class="r">THE SCALE &amp;</span> THE BUILD-UP</h1>
<p class="lede">How the counts compare, and the 18 incidents that came before December, five of them made public through PDPC decisions.</p>
<div class="sh"><h3>LARGEST DISCLOSED COUNTS</h3><em></em></div>
<div class="panel">{bars()}<p class="note">Organisation-reported counts on a linear scale. Records are not unique individuals; one person may appear in several breaches.</p></div>
<div class="pattern"><div><div class="pk">DECEMBER PATTERN</div><div class="pb">17 of 45</div></div>
<div><h4>December disclosures involved NRIC, passport or other identity numbers.</h4>
<p>Changi, Azalea, UOB-Kay Hian, Zero1, Secura Group (shareholder ID numbers), James Cook University, Chan Brothers, MyRepublic, Drinkies.sg (partial NRIC), Rolex Singapore (partial ID numbers), NHG Health, Mount Alvernia Hospital (encrypted NRIC), Singapore Pools, Advancer Global (personal identification details), NTUC Health, the Singapore Police Force and MHC Medical Network. Identity data can't be reset like a password, so expect it to resurface in scams. January so far: 1 of 3 (PEM Confinement Nanny Agency).</p></div></div>
<div class="sh"><h3>OCTOBER &ndash; NOVEMBER</h3><span class="badge">18 incidents</span><em></em></div>
<div class="rows">{''.join(row(r) for r in newest_first(OCTNOV, lambda r: r[0]))}
<div class="row wk"><div class="rd">UPDATE</div><div><div class="rn">Changes on 2 Jan, 11.42pm</div><div class="rs">Since the 2 Jan, 9.08pm SGT edition</div><p>Added SimplyGo (disclosed 2 Jan): 10 customer accounts accessed, with attempted transactions blocked and no funds lost, and about 12,600 NSF concession card photos accessed through a portal photo preview. Now 66 organisations.</p></div></div>
</div>
{LEGEND}{FOOT}
<div class="pn"><b>2 / 3</b> &middot; Continued: organisations affected, by sector &rarr;</div>
'''

# ---------- Page 3: sector map ----------
# Every organisation on pages 1-2 must be classified here (the build fails otherwise).
# full name (as in DEC / OCTNOV): (sector, short label, org type, in a CII sector)
# Org types: L = large enterprise / MNC, S = SME, SU = start-up, P = public sector, NP = non-profit
ORGS = {
 "NHG Health":("hc","NHG Health","P",1), "Alliance Medinet":("hc","Alliance Medinet","S",0),
 "Fullerton Health":("hc","Fullerton Health","L",0), "Doctor Anywhere":("hc","Doctor Anywhere","SU",0),
 "Minmed Group":("hc","Minmed","S",0), "Agency for Integrated Care":("hc","AIC","P",0),
 "Dementia Singapore":("hc","Dementia SG","NP",0), "Mount Alvernia Hospital":("hc","Mount Alvernia","NP",0), "Action for AIDS":("hc","Action for AIDS","NP",0),
 "UOB-Kay Hian":("fsi","UOB-Kay Hian","L",1), "Azalea Investment Mgmt":("fsi","Azalea","L",0),
 "Moneysmart":("fsi","Moneysmart","SU",0), "Seedly":("fsi","Seedly","SU",0),
 "Nium (Instarem)":("fsi","Nium (Instarem)","SU",0), "iChange (Intraco)":("fsi","iChange","S",0),
 "MoneyMax":("fsi","MoneyMax","L",0), "Aspial Lifestyle":("fsi","Aspial Lifestyle","L",0), "Maybank Singapore":("fsi","Maybank SG","L",1), "Endowus":("fsi","Endowus","SU",0),
 "DCS Card Centre":("fsi","DCS Card Centre","S",0),
 "M1":("tel","M1","L",1), "MyRepublic":("tel","MyRepublic","L",1), "Zero1":("tel","Zero1","S",0), "SPH Media":("tel","SPH Media","L",1),
 "Our Second Nature":("ret","Our Second Nature","S",0), "Koufu (EAT app)":("ret","Koufu","L",0),
 "Swee Lee":("ret","Swee Lee","S",0), "Robinsons":("ret","Robinsons","L",0), "Drinkies.sg":("ret","Drinkies.sg","L",0),
 "Beyond The Vines":("ret","Beyond The Vines","S",0), "Angra Wine &amp; Spirit":("ret","Angra Wine","S",0),
 "IKEA Singapore":("ret","IKEA","L",0), "Rolex Singapore":("ret","Rolex","L",0), "Singapore Pools":("ret","Singapore Pools","P",0), "Courts":("ret","Courts","L",0),
 "SimplyGo":("avi","SimplyGo","P",1), "Changi Airport Group":("avi","Changi","L",1), "Singapore Airlines":("avi","SIA","L",1), "Parking.sg":("avi","Parking.sg","P",0), "SATS":("avi","SATS","L",1),
 "Pick! Network":("dig","Pick! Network","P",0), "Toku":("dig","Toku","S",0), "Plaud":("dig","Plaud","SU",0),
 "Atlas Kitchen":("dig","Atlas Kitchen","SU",0), "Sgcarmart / MyCarForum":("dig","Sgcarmart","SU",0),
 "CapitaStar (CapitaLand)":("dig","CapitaStar","L",0),
 "The Assembly Place":("trv","Assembly Place","S",0), "Chan Brothers":("trv","Chan Brothers","L",0), "CTC Travel":("trv","CTC Travel","L",0), "Wego":("trv","Wego","SU",0), "Advancer Global":("corp","Advancer Global","S",0), "Singapore Police Force":("gov","Police (SPF)","P",1),
 "Secura Group":("corp","Secura Group","S",0), "GMP Recruitment Services":("corp","GMP Recruitment","S",0), "KLP LLP":("corp","KLP LLP","S",0), "Rajah &amp; Tann Singapore":("corp","Rajah &amp; Tann","L",0),
 "YMCA":("edu","YMCA","NP",0), "NTUC LearningHub":("edu","NTUC LearningHub","L",0), "Parkway Pantai (IHH)":("hc","Parkway Pantai","L",0), "NTUC Health":("hc","NTUC Health","NP",0), "Thomson Medical":("hc","Thomson Medical","L",0), "Cordlife Group":("hc","Cordlife","S",0), "MHC Medical Network":("hc","MHC Medical","L",0), "Singapore Counselling Centre":("hc","SG Counselling","S",0), "PEM Confinement Nanny Agency":("hc","PEM Confinement","S",0), "James Cook University":("edu","JCU Singapore","L",0),
}
# key: (label, short name for the lede, colour, x, y, column widths) - x/y are pixel positions on the 1440px-wide map (see sg_outline.json)
ZONES = {
 "dig":("Digital platforms","digital platforms","#ff7cc8",762,287,[136,136]),
 "hc":("Healthcare &amp; care","healthcare","#ff6b8b",216,161,[150,160,160,156]),
 "fsi":("Financial services","financial services","#7ad65a",173,287,[150,112,140,138]),
 "tel":("Telcos &amp; media","telcos and media","#b48bff",549,69,[80,134]),
 "edu":("Education &amp; NGOs","education and NGOs","#c9d1e6",1064,297,[160]),
 "ret":("Retail, F&amp;B &amp; brands","retail","#ffa04d",130,389,[166,110,100,110,126]),
 "avi":("Aviation &amp; transport","aviation and transport","#6aa6ff",979,400,[112,94,79]),
 "corp":("Business services","business services","#a3aecb",799,393,[160]),
 "gov":("Government","government","#ffd166",612,583,[160]),
 "trv":("Travel &amp; hospitality","travel","#3fdcc9",494,494,[146,126]),
}
TYPES = [("L","Large enterprise / MNC"),("S","SME"),("SU","Start-up"),("P","Public sector"),("NP","Non-profit")]
ESTIMATED = "Alliance Medinet, Minmed, iChange, Zero1, The Assembly Place, Secura Group, MyRepublic, Chan Brothers, JCU Singapore, DCS Card Centre, GMP Recruitment, NTUC LearningHub, CTC Travel, Advancer Global, KLP LLP, Cordlife, MHC Medical, SG Counselling and PEM Confinement"

import json, re
STATUS = {c[0]:(c[7], c[9]) for c in DEC + JAN}
STATUS.update({r[1]:(r[3], r[6] if len(r) > 6 else 0) for r in OCTNOV})
missing = set(STATUS) - set(ORGS); extra = set(ORGS) - set(STATUS)
assert not missing and not extra, ("classify on page 3", missing, extra)

ROWH, HEAD, PAD, CGAP = 22, 26, 10, 8
def zone_html(k):
    label, _, col, x, y, colw = ZONES[k]; ncol = len(colw)
    items = [(n,)+v for n,v in ORGS.items() if v[0]==k]
    nrow = -(-len(items)//ncol)
    w, h = PAD*2 + sum(colw) + CGAP*(ncol-1), HEAD + nrow*ROWH + PAD
    chips = []
    for n,_,short,t,cii in items:
        st, new = STATUS[n]
        chips.append(f'<div class="chip{" cnew" if new else ""}"><i class="sd {st}"></i><span>{short}</span><em class="tt t{t}">{t}</em>{"<b class=cii>&#9670;</b>" if cii else ""}</div>')
    return (x, y, w, h), f'<div class="zone" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;--zc:{col}"><div class="zh"><span>{label}</span><b>{len(items)}</b></div><div class="zg" style="grid-template-columns:{' '.join(f'{c}px' for c in colw)}">{"".join(chips)}</div></div>'

OUTL = json.loads((OUT/"sg_outline.json").read_text())
def path(pts): return "M"+"L".join(f"{x},{y}" for x,y in pts)+"Z"
LANDD = path(OUTL["pts"]) + "".join(path(i) for i in OUTL["islands"])
def mapsvg():
    W, H, k, sc = OUTL["w"], OUTL["h"], OUTL["k"], OUTL["s"]
    X = lambda lon: (lon-OUTL["lon0"])*k*sc
    Y = lambda lat: (OUTL["lat1"]-lat)*sc
    def dms(v, h): d=int(v); m=round((v-d)*60); return f"{d}&#176;{m:02d}&#8242;{h}"
    g, gt = [], []
    for i in range(1, 10):
        lon = 103.60 + i*0.05; x = X(lon)
        if 30 < x < W-90: g.append(f'<line x1="{x:.1f}" y1="0" x2="{x:.1f}" y2="{H}"/>'); gt.append(f'<text x="{x+6:.1f}" y="18" class="gl">{dms(lon,"E")}</text>')
    for i in range(0, 7):
        lat = 1.20 + i*0.05; y = Y(lat)
        if 30 < y < H-20: g.append(f'<line x1="0" y1="{y:.1f}" x2="{W}" y2="{y:.1f}"/>'); gt.append(f'<text x="76" y="{y-6:.1f}" class="gl">{dms(lat,"N")}</text>')
    rip, masks = [], []
    for n,(o,op) in enumerate(((7,.30),(16,.18),(27,.10))):
        masks.append(f'<mask id="rm{n}" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><path d="{LANDD}" fill="none" stroke="#fff" stroke-width="{2*o+1.2}" stroke-linejoin="round"/><path d="{LANDD}" fill="#000" stroke="#000" stroke-width="{2*o-1.2}" stroke-linejoin="round"/></mask>')
        rip.append(f'<rect width="{W}" height="{H}" fill="#5b8fff" opacity="{op}" mask="url(#rm{n})"/>')
    km = sc/110.574
    def lab(x,y,t,c="wl"): return f'<text x="{x}" y="{y}" class="{c}">{t}</text>'
    return f'''<svg class="isl" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs><linearGradient id="land" x1="0" y1="0" x2="0.35" y2="1"><stop offset="0" stop-color="#17295a"/><stop offset="1" stop-color="#0c1736"/></linearGradient>
<filter id="gl" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="12"/></filter>{"".join(masks)}</defs>
<g class="grat">{"".join(g)}</g>
{"".join(rip)}
<path d="{LANDD}" fill="#3a6fe8" opacity=".28" filter="url(#gl)"/>
<path d="{LANDD}" fill="url(#land)" stroke="#7aa5ff" stroke-width="1.3" stroke-linejoin="round"/>
{"".join(gt)}{lab(150,62,"STRAITS OF JOHOR")}{lab(1010,800,"SINGAPORE STRAIT")}
{lab(1072,152,"Pulau Ubin","il")}{lab(1252,124,"Pulau Tekong","il")}
<g transform="translate(1388,64)" class="na"><path d="M0,-22 L8,6 L0,0 L-8,6Z" fill="#c9d1e3"/><path d="M0,-22 L0,0 L-8,6Z" fill="#7d8bb0"/><text x="0" y="26" text-anchor="middle">N</text></g>
<g transform="translate(96,{H-34})" class="sb"><rect x="0" y="0" width="{2.5*km:.1f}" height="6" fill="#c9d1e3"/><rect x="{2.5*km:.1f}" y="0" width="{2.5*km:.1f}" height="6" fill="none" stroke="#c9d1e3" stroke-width="1.2"/><text x="0" y="24">0</text><text x="{2.5*km:.1f}" y="24" text-anchor="middle">2.5</text><text x="{5*km:.1f}" y="24" text-anchor="middle">5 km</text></g>
</svg>'''
def inside(x,y,P=OUTL["pts"]):
    c=False
    for i in range(len(P)):
        (x1,y1),(x2,y2)=P[i-1],P[i]
        if (y1>y)!=(y2>y) and x < x1+(y-y1)*(x2-x1)/(y2-y1): c=not c
    return c
boxes, zhtml = [], []
for k in ZONES:
    b, h = zone_html(k); boxes.append((k,b)); zhtml.append(h)
for k,(x,y,w,h) in boxes:   # layout check: zones stay on the island and don't overlap
    edge = [(x+d,y) for d in range(0,w+1,6)]+[(x+d,y+h) for d in range(0,w+1,6)]+[(x,y+d) for d in range(0,h+1,6)]+[(x+w,y+d) for d in range(0,h+1,6)]
    for cx,cy in edge:
        assert inside(cx,cy), ("zone off island", k, cx, cy)
for i,(k1,a) in enumerate(boxes):
    for k2,b in boxes[i+1:]:
        assert a[0]+a[2]<=b[0] or b[0]+b[2]<=a[0] or a[1]+a[3]<=b[1] or b[1]+b[3]<=a[1], ("zones overlap",k1,k2)

tcount = {t:sum(1 for v in ORGS.values() if v[2]==t) for t,_ in TYPES}
ciis = [v[1] for v in ORGS.values() if v[3]]
mx = max(tcount.values())
tbars = "".join(f'<div class="tb"><div class="tl"><em class="tt t{t}">{t}</em>{lab}</div><div class="bt"><div class="bar" style="width:{tcount[t]/mx*100}%"></div></div><div class="bv">{tcount[t]}</div></div>' for t,lab in TYPES)
nsec = len(ZONES)
big3 = sorted(ZONES, key=lambda k: -sum(1 for v in ORGS.values() if v[0]==k))[:3]
big3n = sum(1 for v in ORGS.values() if v[0] in big3)
ASAT = re.search(r"as at (.+? SGT)", FOOT).group(1)
KICK = re.search(r'<div class="kicker">.*?</div>', p1, re.S).group(0)

p3 = f'''
{KICK}
<h1 class="h1b"><span class="r">AFFECTED,</span> BY SECTOR</h1>
<p class="lede">All {len(ORGS)} organisations, grouped into {nsec} sectors on a map of Singapore. {ZONES[big3[0]][1].capitalize()}, {ZONES[big3[1]][1]} and {ZONES[big3[2]][1]} account for {big3n} of them. Dot colour shows incident status; the tag shows organisation type.</p>
<div class="mapwrap" style="height:{OUTL["h"]}px">{mapsvg()}
{"".join(zhtml)}
<div class="mapnote">Zones group organisations by sector; they do not show where incidents happened.</div></div>
<div class="mkey"><div><i class="sd red"></i>Confirmed unauthorised access</div><div><i class="sd yel"></i>Confirmed / exfiltrated data</div><div><i class="sd blu"></i>Still under investigation</div><div><b class="cii">&#9670;</b>In a CII sector</div><div><span class="cnew kx">Name</span>Added this update</div></div>
<div class="p3g">
<div class="panel"><div class="ph">BY ORGANISATION TYPE</div>{tbars}<p class="note">SME: annual revenue up to S$100M or up to 200 staff (Enterprise Singapore). Size is estimated where not published: {ESTIMATED}.</p></div>
<div class="panel ciip"><div class="ph">CRITICAL INFORMATION INFRASTRUCTURE</div><div class="cb2"><b>{len(ciis)}</b><span>organisations operate in CII sectors: aviation, land transport, healthcare, telecoms, media, banking &amp; finance, and government.</span></div><p>{", ".join(ciis)}.</p><p class="ot"><b>0</b> reported any operational technology (OT) impact. Every one of these incidents hit IT systems such as booking platforms, CRM and customer databases.</p><p class="note">Sector only. Which organisations are formally designated as CII owners is not public.</p></div>
</div>
<p class="foot">Based on public disclosures as at {ASAT}. Sector and organisation-type tags are this tracker's own classification from public information. Map: contains information from the Master Plan 2014 Subzone Boundary (Web) from data.gov.sg, used under the Singapore Open Data Licence version 1.0.</p>
<div class="pn"><b>3 / 3</b></div>
'''

(OUT/"p1.html").write_text(page(p1))
(OUT/"p2.html").write_text(page(p2))
(OUT/"p3.html").write_text(page(p3))
print("total K", total)
