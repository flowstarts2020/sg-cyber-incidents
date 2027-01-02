#!/usr/bin/env python3
"""Chinese (zh) and Malay (ms) versions of the tracker pages for the live page's language buttons.

How it works
- translate(html, lang) swaps each text node of a generated page (p1/p2/p3.html) for its translation.
- Fixed text is looked up in TR: {English text exactly as it appears in the HTML: (Chinese, Malay)}.
  Keys keep HTML entities as gen.py writes them (&amp; &ndash; &rsquo; ...).
- Text that changes every run (counts, dates, times, the "as at" footnotes, the page-3 lede, the
  page-2 UPDATE box headings) is handled by the pattern rules in rule().
- Organisation names stay in English in every language.
- Anything not found falls back to English and is listed by missing(), so each update run can add
  the new card text, update box text and any changed stat text to TR.
"""
import re

MON = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
MS_MON = ["JAN", "FEB", "MAC", "APR", "MEI", "JUN", "JUL", "OGO", "SEP", "OKT", "NOV", "DIS"]

def _m(mon):
    return MON.index(mon[:3].upper()) + 1

def tm(t, lang):
    """'1.45pm' / '9pm' / '11.30am' -> 下午1时45分 / 1.45 petang."""
    m = re.fullmatch(r"(\d{1,2})(?:\.(\d{2}))?(am|pm)", t.strip())
    if not m:
        return t
    h, mi, ap = int(m.group(1)), m.group(2), m.group(3)
    if lang == "zh":
        return f"{'上午' if ap == 'am' else '下午' if h < 6 or h == 12 else '晚上'}{h}时" + (f"{int(mi)}分" if mi and mi != "00" else "")
    part = "pagi" if ap == "am" else ("tengah hari" if h == 12 else "petang" if h < 7 else "malam")
    return f"{h}{'.' + mi if mi else ''} {part}"

def dt(d, lang, year=True):
    """'29 Dec 2026' or '29 Dec' -> 2026年12月29日 / 29 Dis 2026."""
    m = re.fullmatch(r"(\d{1,2}) ([A-Za-z]{3})(?: (\d{4}))?", d.strip())
    if not m:
        return d
    day, mon, yr = int(m.group(1)), _m(m.group(2)), m.group(3)
    if lang == "zh":
        return (f"{yr}年" if yr and year else "") + f"{mon}月{day}日"
    return f"{day} {MS_MON[mon - 1].title()}" + (f" {yr}" if yr and year else "")

def asat(s, lang):
    """'29 Dec 2026, 1.45pm SGT' -> 2026年12月29日下午1时45分（新加坡时间） / 29 Dis 2026, 1.45 petang (waktu Singapura)."""
    m = re.fullmatch(r"(.+?), (\S+?)(?: SGT)?", s.strip())
    if not m:
        return s
    if lang == "zh":
        return f"{dt(m.group(1), 'zh')}{tm(m.group(2), 'zh')}（新加坡时间）"
    return f"{dt(m.group(1), 'ms')}, {tm(m.group(2), 'ms')} (waktu Singapura)"

SECT = {  # page-3 lede short sector names (ZONES[k][1] in gen.py)
    "financial services": ("金融服务", "perkhidmatan kewangan"), "healthcare": ("医疗", "penjagaan kesihatan"),
    "retail": ("零售", "runcit"), "digital platforms": ("数码平台", "platform digital"),
    "telcos and media": ("电信与媒体", "telko dan media"), "education and NGOs": ("教育与非政府组织", "pendidikan dan NGO"),
    "aviation and transport": ("航空与交通", "penerbangan dan pengangkutan"), "business services": ("商业服务", "perkhidmatan perniagaan"),
    "travel": ("旅游", "pelancongan"), "government": ("政府", "kerajaan"),
}

FOOT_ZH = ("根据截至{a}的公开披露。日期为披露日期，而非入侵日期。数字为机构公布的估计；“未披露”表示没有公开人数。"
           "本追踪表包括经个人资料保护委员会（PDPC）裁决首次公开的事件，这些事件发生于披露前数月甚至数年。"
           "条目与Paul Lee整理的《2026年新加坡网络安全事件时间表》交叉核对（来源：《海峡时报》、亚洲新闻台、《商业时报》、AsiaOne、《联合早报》、监管通告）。"
           "Parking.sg（由开放政府产品署开发）及Singapore Police Force属公共机构，不受《个人资料保护法》（PDPA）管辖，而是适用《公共部门（治理）法》及政府的数据安全规定。完整更新记录（英文）请切换至English。")
FOOT_MS = ("Berdasarkan pendedahan awam setakat {a}. Tarikh ialah tarikh pendedahan, bukan tarikh pencerobohan. "
           "Angka ialah anggaran yang dilaporkan organisasi; &ldquo;tidak didedahkan&rdquo; bermakna tiada jumlah awam dinyatakan. "
           "Penjejak ini termasuk insiden yang mula didedahkan melalui keputusan PDPC, yang berlaku beberapa bulan atau tahun sebelum didedahkan. "
           "Entri disemak silang dengan &ldquo;Singapore Cyber Incidents Timeline 2026&rdquo; susunan Paul Lee (sumber: Straits Times, CNA, AsiaOne, "
           "Business Times, Lianhe Zaobao, notis kawal selia). Parking.sg (dibina oleh Open Government Products) dan Singapore Police Force ialah agensi awam yang tidak diliputi PDPA; sebaliknya Akta Sektor Awam (Tadbir Urus) dan peraturan keselamatan data Kerajaan terpakai. "
           "Log kemas kini penuh (Bahasa Inggeris): tukar ke English.")
FOOT3_ZH = ("根据截至{a}的公开披露。行业及机构类型标签为本追踪表根据公开资料自行分类。"
            "地图：包含来自data.gov.sg的2014年总蓝图分区边界（网络版）资料，依据新加坡开放数据许可证1.0版使用。")
FOOT3_MS = ("Berdasarkan pendedahan awam setakat {a}. Tag sektor dan jenis organisasi ialah klasifikasi penjejak ini sendiri daripada maklumat awam. "
            "Peta: mengandungi maklumat daripada Master Plan 2014 Subzone Boundary (Web) dari data.gov.sg, digunakan di bawah Singapore Open Data Licence versi 1.0.")

def rule(t, lang):
    """Pattern translations for text that changes from run to run. Returns None if no rule applies."""
    z = lang == "zh"
    m = re.fullmatch(r"(\d{2}) ([A-Z]{3})", t)                                   # card / row date
    if m:
        return f"{_m(m.group(2))}月{int(m.group(1))}日" if z else f"{m.group(1)} {MS_MON[_m(m.group(2)) - 1]}"
    m = re.fullmatch(r"(\d{1,2}) ([A-Z]{3}) &ndash; (\d{1,2}) ([A-Z]{3}) (\d{4})", t)   # kicker range
    if m:
        a, b, c, d, y = m.groups()
        if z:
            return f"{y}年{_m(b)}月{int(a)}日 &ndash; {_m(d)}月{int(c)}日"
        return f"{a} {MS_MON[_m(b) - 1]} &ndash; {c} {MS_MON[_m(d) - 1]} {y}"
    m = re.fullmatch(r"(\d+) ORGANISATIONS\.", t)
    if m:
        return f"{m.group(1)}家机构。" if z else f"{m.group(1)} ORGANISASI."
    m = re.fullmatch(r"([\d.]+)M\+ RECORDS\.", t)
    if m:
        return f"{float(m.group(1)) * 100:g}万+个人数据泄露。" if z else f"{m.group(1)} JUTA+ REKOD."
    m = re.fullmatch(r"([\d.]+)M\+", t)                                            # stat card total
    if m:
        return f"{float(m.group(1)) * 100:g}万+" if z else f"{m.group(1)} juta+"
    m = re.fullmatch(r"records across the (\d+) disclosures that gave a count", t)
    if m:
        return f"个人数据泄露，来自{m.group(1)}宗公布人数的披露" if z else f"rekod daripada {m.group(1)} pendedahan yang memberi jumlah"
    m = re.fullmatch(r"(\d+) incidents", t)
    if m:
        return f"{m.group(1)}宗事件" if z else f"{m.group(1)} insiden"
    m = re.fullmatch(r"(\d+) of (\d+)", t)
    if m:
        return f"{m.group(1)} / {m.group(2)}" if z else f"{m.group(1)} daripada {m.group(2)}"
    m = re.fullmatch(r"Changes on (\d{1,2} \w{3}), (\S+)", t)
    if m:
        return f"{dt(m.group(1), 'zh')}{tm(m.group(2), 'zh')}的更新" if z else f"Perubahan pada {dt(m.group(1), 'ms')}, {tm(m.group(2), 'ms')}"
    m = re.fullmatch(r"Since the (\d{1,2} \w{3}), (\S+) SGT edition", t)
    if m:
        return f"自{dt(m.group(1), 'zh')}{tm(m.group(2), 'zh')}版本以来" if z else f"Sejak edisi {dt(m.group(1), 'ms')}, {tm(m.group(2), 'ms')}"
    m = re.fullmatch(r"All (\d+) organisations, grouped into (\d+) sectors on a map of Singapore\. (.+) account for (\d+) of them\. "
                     r"Dot colour shows incident status; the tag shows organisation type\.", t)
    if m:
        n, k, secs, c = m.groups()
        parts = [p.strip() for p in re.split(r",| and ", secs) if p.strip()]
        names = [SECT.get(p.lower(), (p, p))[0 if z else 1] for p in parts]
        if z:
            return f"全部{n}家机构按{k}个行业分布在新加坡地图上。{'、'.join(names[:-1])}和{names[-1]}占其中{c}家。圆点颜色代表事件状态；标签代表机构类型。"
        s = ", ".join(names[:-1]) + " dan " + names[-1]
        return (f"Kesemua {n} organisasi, dikumpulkan kepada {k} sektor pada peta Singapura. {s[0].upper() + s[1:]} membentuk {c} daripadanya. "
                "Warna titik menunjukkan status insiden; tag menunjukkan jenis organisasi.")
    m = re.match(r"Based on public disclosures as at (.+? SGT)\.", t)
    if m:
        a = asat(m.group(1), lang)
        if "Sector and organisation-type tags" in t:
            return (FOOT3_ZH if z else FOOT3_MS).format(a=a)
        return (FOOT_ZH if z else FOOT_MS).format(a=a)
    return None

# English text exactly as in the HTML: (Chinese, Malay)
TR = {
 # page 1: heading, stats, legend
 "SINGAPORE": ("新加坡", "SINGAPURA"),
 "Ten weeks of disclosed cyber incidents in Singapore.": ("新加坡十周来已披露的网络安全事件。", "Sepuluh minggu insiden siber yang didedahkan di Singapura."),
 "JANUARY 2027": ("2027年一月", "JANUARI 2027"),
 "1 incident": ("1宗事件", "1 insiden"),
 "Healthcare, finance and fintech, a card issuer, retailers, law and audit firms, a recruitment agency, telcos, aviation, public transport ticketing, consumer apps, a government app and the police all reported breaches. Changi Airport Group's 1.7 million passenger records and NHG Health's 1.1 million patients and residents make up nearly half of everything quantified.":
  ("医疗、金融与金融科技、一家发卡机构、零售商、律师及审计事务所、一家招聘公司、电信、航空、公共交通票务、消费应用、一个政府应用及警方都通报了数据外泄。樟宜机场集团的170万条乘客记录和NHG Health的110万名病人及居民，占所有已量化数字近一半。",
   "Penjagaan kesihatan, kewangan dan fintech, sebuah pengeluar kad, peruncit, firma guaman dan audit, sebuah agensi pengambilan pekerja, telko, penerbangan, tiket pengangkutan awam, aplikasi pengguna, sebuah aplikasi kerajaan dan pihak polis semuanya melaporkan pencerobohan. 1.7 juta rekod penumpang Changi Airport Group dan 1.1 juta pesakit serta penduduk NHG Health membentuk hampir separuh daripada semua angka yang dikira."),
 "organisations disclosed incidents": ("家机构披露事件", "organisasi mendedahkan insiden"),
 "healthcare &amp; care organisations hit: six in Oct&ndash;Nov, then NHG Health (24 Dec), Mount Alvernia (26 Dec), Parkway Pantai and Action for AIDS (29 Dec), NTUC Health and Thomson Medical (30 Dec), Cordlife and MHC Medical Network (31 Dec), and Singapore Counselling Centre and PEM Confinement Nanny Agency (1 Jan)":
  ("家医疗与护理机构受影响：10至11月有六家，之后是NHG Health（12月24日）、Mount Alvernia（12月26日）、Parkway Pantai和Action for AIDS（12月29日）、NTUC Health和Thomson Medical（12月30日）、Cordlife和MHC Medical Network（12月31日），以及Singapore Counselling Centre和PEM Confinement Nanny Agency（1月1日）",
   "organisasi penjagaan kesihatan terjejas: enam pada Okt&ndash;Nov, kemudian NHG Health (24 Dis), Mount Alvernia (26 Dis), Parkway Pantai dan Action for AIDS (29 Dis), NTUC Health dan Thomson Medical (30 Dis), Cordlife dan MHC Medical Network (31 Dis), serta Singapore Counselling Centre dan PEM Confinement Nanny Agency (1 Jan)"),
 "HIV &amp; STI testing charity (Anonymous Testing Service)": ("艾滋病毒与性病检测慈善团体（匿名检测服务）", "Badan amal ujian HIV &amp; STI (Perkhidmatan Ujian Tanpa Nama)"),
 "traced to third-party providers (SIA, SATS, Koufu, Secura, Swee Lee, Chan Brothers, MyRepublic, NTUC LearningHub, Endowus via Nightfall, the Singapore Police Force via its system vendor, Singapore Counselling Centre via Mindlistic, and Robinsons, Beyond The Vines and IKEA via Yotpo)":
  ("宗事件源自第三方服务商（SIA、SATS、Koufu、Secura、Swee Lee、Chan Brothers、MyRepublic、NTUC LearningHub、经Nightfall的Endowus、经系统供应商的Singapore Police Force、经Mindlistic的Singapore Counselling Centre，以及经Yotpo的Robinsons、Beyond The Vines和IKEA）",
   "dikesan kepada penyedia pihak ketiga (SIA, SATS, Koufu, Secura, Swee Lee, Chan Brothers, MyRepublic, NTUC LearningHub, Endowus melalui Nightfall, Singapore Police Force melalui vendor sistemnya, Singapore Counselling Centre melalui Mindlistic, dan Robinsons, Beyond The Vines serta IKEA melalui Yotpo)"),
 "DECEMBER": ("十二月", "DISEMBER"),
 "NEW": ("新", "BARU"),
 "Confirmed / exfiltrated data": ("已确认／数据外泄", "Disahkan / data dicuri keluar"),
 "Confirmed unauthorised access": ("已确认未经授权访问", "Akses tanpa kebenaran disahkan"),
 "Still under investigation": ("仍在调查中", "Masih disiasat"),
 "Number not disclosed": ("未披露人数", "Jumlah tidak didedahkan"),
 "Impact under investigation": ("影响仍在调查", "Kesan masih disiasat"),
 "Confirmed": ("已确认", "Disahkan"),
 "unauthorised access": ("未经授权访问", "akses tanpa kebenaran"),
 "Confirmed /": ("已确认／", "Disahkan /"),
 "exfiltrated data": ("数据外泄", "data dicuri keluar"),
 "data impact": ("（数据影响）", "(kesan data)"),
 "&middot; Continued: largest counts and October&ndash;November incidents &rarr;": ("&middot; 续：最大披露数字及10至11月事件 &rarr;", "&middot; Bersambung: jumlah terbesar dan insiden Oktober&ndash;November &rarr;"),
 # card units
 "investors &amp; bondholders": ("名投资者与债券持有人", "pelabur &amp; pemegang bon"),
 "clients": ("名客户", "pelanggan"), "shareholders": ("名股东", "pemegang saham"), "diners": ("名食客", "pengunjung restoran"),
 "broadband customers": ("名宽频顾客", "pelanggan jalur lebar"), "records": ("条记录", "rekod"), "passengers": ("名乘客", "penumpang"), "parking records": ("条停车记录", "rekod letak kereta"), "customers": ("名顾客", "pelanggan"),
 "people": ("人", "orang"), "patients": ("名病人", "pesakit"),
 # card subtitles
 "Private equity investment": ("私募股权投资", "Pelaburan ekuiti persendirian"),
 "Brokerage": ("证券经纪", "Broker saham"),
 "Telecommunications operator": ("电信业者", "Pengendali telekomunikasi"),
 "Co-living operator": ("共居业者", "Pengendali penginapan bersama"),
 "Security services (SGX Catalist-listed)": ("保安服务（新交所凯利板上市）", "Perkhidmatan keselamatan (tersenarai di SGX Catalist)"),
 "Electronic payment services": ("电子支付服务", "Perkhidmatan pembayaran elektronik"),
 "F&amp;B operations platform": ("餐饮营运平台", "Platform operasi F&amp;B"),
 "Aviation &amp; air cargo hub": ("航空与空运枢纽", "Hab penerbangan &amp; kargo udara"),
 "Private education (SG campus)": ("私立教育（新加坡校区）", "Pendidikan swasta (kampus SG)"),
 "Online automotive platform": ("网上汽车平台", "Platform automotif dalam talian"),
 "Government parking app (Open Government Products)": ("政府停车应用（开放政府产品署）", "Aplikasi letak kereta kerajaan (Open Government Products)"),
 "F&amp;B / food court operator": ("餐饮／美食阁业者", "Pengendali F&amp;B / medan selera"),
 "Music instruments retailer": ("乐器零售商", "Peruncit alat muzik"),
 "Travel agency (incl. Chan's World Holidays)": ("旅行社（包括Chan's World Holidays）", "Agensi pelancongan (termasuk Chan's World Holidays)"),
 "Department store (Yotpo loyalty platform)": ("百货公司（Yotpo会员积分平台）", "Gedung beli-belah (platform kesetiaan Yotpo)"),
 "Online drinks delivery (Asia Pacific Breweries)": ("网上饮料配送（亚太酿酒厂）", "Penghantaran minuman dalam talian (Asia Pacific Breweries)"),
 "Pawnbroker (SGX-listed)": ("当铺（新交所上市）", "Pajak gadai (tersenarai di SGX)"),
 "Fashion brand (Yotpo loyalty platform)": ("时尚品牌（Yotpo会员积分平台）", "Jenama fesyen (platform kesetiaan Yotpo)"),
 "Wine &amp; spirits wholesaler": ("葡萄酒与烈酒批发商", "Pemborong wain &amp; minuman keras"),
 "Cross-border payments (fintech)": ("跨境支付（金融科技）", "Pembayaran rentas sempadan (fintech)"),
 "Personal finance platform": ("个人理财平台", "Platform kewangan peribadi"),
 "Home furnishing retailer (Yotpo reviews platform)": ("家居零售商（Yotpo评论平台）", "Peruncit perabot rumah (platform ulasan Yotpo)"),
 "Luxury watchmaker (Singapore customers)": ("名表制造商（新加坡顾客）", "Pembuat jam tangan mewah (pelanggan Singapura)"),
 "Pawnbroking &amp; jewellery (Maxi-Cash, Lee Hwa, Goldheart)": ("典当与珠宝（Maxi-Cash、利华、Goldheart）", "Pajak gadai &amp; barang kemas (Maxi-Cash, Lee Hwa, Goldheart)"),
 "Mall &amp; workspace rewards app": ("商场与办公空间奖励应用", "Aplikasi ganjaran pusat beli-belah &amp; ruang kerja"),
 "Public healthcare cluster (with Synapxe)": ("公共医疗集群（与Synapxe）", "Kluster kesihatan awam (bersama Synapxe)"),
 "Private hospital": ("私立医院", "Hospital swasta"),
 "Travel booking platform (hotel bookings)": ("旅游预订平台（酒店预订）", "Platform tempahan pelancongan (tempahan hotel)"),
 "Bank (Maybank2u SG Web banking)": ("银行（Maybank2u SG网上银行）", "Bank (perbankan web Maybank2u SG)"),
 "Digital wealth platform (via vendor Nightfall)": ("数码理财平台（经供应商Nightfall）", "Platform kekayaan digital (melalui vendor Nightfall)"),
 "Training provider (via a third-party provider)": ("培训机构（经第三方服务商）", "Penyedia latihan (melalui penyedia pihak ketiga)"),
 "Private hospitals (Gleneagles, Mount Elizabeth, Novena, Parkway East)": ("私立医院（鹰阁、伊丽莎白、诺维娜、百汇东海岸）", "Hospital swasta (Gleneagles, Mount Elizabeth, Novena, Parkway East)"),
 # card descriptions (December)
 "Names, emails, contact details, NRIC and passport numbers accessed without authorisation.":
  ("姓名、电邮、联络资料、身份证及护照号码遭未经授权访问。", "Nama, e-mel, butiran hubungan, nombor NRIC dan pasport diakses tanpa kebenaran."),
 "Count raised from ~85,000 on 22 Dec after review of its account opening service. NRIC/FIN, passport, contact, trading account and employment details. MAS said assets were safe; no unauthorised transactions found.":
  ("12月22日检讨开户服务后，人数从约8万5000人上调。涉及身份证／准证、护照、联络、交易账户及就业资料。金管局表示资产安全，未发现未经授权交易。",
   "Jumlah dinaikkan daripada ~85,000 pada 22 Dis selepas semakan perkhidmatan pembukaan akaun. NRIC/FIN, pasport, butiran hubungan, akaun dagangan dan pekerjaan. MAS berkata aset selamat; tiada transaksi tanpa kebenaran ditemui."),
 "Breach detected 25 Nov. Subscribers' names, NRIC, contact details and residential addresses compromised.":
  ("11月25日发现入侵。用户姓名、身份证号码、联络资料及住址遭泄露。", "Pencerobohan dikesan 25 Nov. Nama, NRIC, butiran hubungan dan alamat kediaman pelanggan terjejas."),
 "Unauthorised third-party access to its Campus student hostel website. No highly sensitive personal data reported.":
  ("第三方未经授权访问其Campus学生宿舍网站。未报告涉及高度敏感个人资料。", "Akses tanpa kebenaran oleh pihak ketiga ke laman web asrama pelajar Campus. Tiada data peribadi yang sangat sensitif dilaporkan."),
 "Former scrutineering provider Reliance Advisory Services had its Microsoft 365 accessed; documents incl. a 2023 shareholder register with names, ID numbers, addresses and shareholdings were extracted and published. Secura's own systems not involved.":
  ("前监票服务商Reliance Advisory Services的Microsoft 365遭入侵；包括2023年股东名册（含姓名、身份号码、地址及持股）在内的文件被窃取并公开。Secura本身系统未受影响。",
   "Microsoft 365 bekas penyedia pemeriksa undi Reliance Advisory Services diceroboh; dokumen termasuk daftar pemegang saham 2023 dengan nama, nombor ID, alamat dan pegangan saham dicuri dan diterbitkan. Sistem Secura sendiri tidak terlibat."),
 "Unauthorised server access disrupted online services, later partly restored. Whether customer data was accessed is not yet established.":
  ("服务器遭未经授权访问，导致网上服务中断，后来部分恢复。顾客资料是否被访问尚未确定。", "Akses tanpa kebenaran ke pelayan mengganggu perkhidmatan dalam talian, kemudian dipulihkan sebahagiannya. Sama ada data pelanggan diakses masih belum dipastikan."),
 "Order records compromised across 74 merchant accounts using the platform.":
  ("使用该平台的74个商家账户的订单记录遭泄露。", "Rekod pesanan terjejas merentasi 74 akaun peniaga yang menggunakan platform itu."),
 "Cloud support environment breached; flight-booking data incl. passport information exfiltrated. Airport operations unaffected.":
  ("云端支持环境遭入侵；包括护照资料在内的航班预订数据被窃取。机场运作未受影响。", "Persekitaran sokongan awan diceroboh; data tempahan penerbangan termasuk maklumat pasport dicuri. Operasi lapangan terbang tidak terjejas."),
 "Current and former students' contact, residential and identification details exposed from Singapore systems.":
  ("新加坡系统中现有及前学生的联络、住址及身份资料外泄。", "Butiran hubungan, kediaman dan pengenalan pelajar semasa dan bekas terdedah daripada sistem Singapura."),
 "Shared membership records: names, email, mobile, date of birth, address and vehicle registration possibly accessed. Passwords reset.":
  ("共用会员记录：姓名、电邮、手机号码、出生日期、地址及车牌号码可能遭访问。密码已重设。", "Rekod keahlian dikongsi: nama, e-mel, nombor telefon bimbit, tarikh lahir, alamat dan nombor pendaftaran kenderaan mungkin diakses. Kata laluan ditetapkan semula."),
 "Accessed on 12 Dec via a misconfigured third-party login service: licence plates, parking locations, times and amounts paid. No names, NRIC or card data.":
  ("12月12日经配置错误的第三方登录服务遭访问：车牌、停车地点、时间及缴付金额。不涉及姓名、身份证或银行卡资料。", "Diakses pada 12 Dis melalui perkhidmatan log masuk pihak ketiga yang salah konfigurasi: nombor plat, lokasi letak kereta, masa dan jumlah dibayar. Tiada nama, NRIC atau data kad."),
 "Archived backup at a former IT vendor accessed: names, email, mobile, encrypted passwords up to Apr 2022. No card details. Occurred May 2026.":
  ("前IT供应商存放的存档备份遭访问：截至2022年4月的姓名、电邮、手机号码及加密密码。不涉及银行卡资料。事发于2026年5月。", "Sandaran arkib di bekas vendor IT diakses: nama, e-mel, nombor telefon bimbit, kata laluan disulitkan sehingga Apr 2022. Tiada butiran kad. Berlaku Mei 2026."),
 "Service provider confirmed on 13 Dec that customers' names, emails and/or phone numbers were downloaded. No payment data or passwords affected.":
  ("服务商于12月13日确认，顾客的姓名、电邮及／或电话号码被下载。付款资料及密码未受影响。", "Penyedia perkhidmatan mengesahkan pada 13 Dis bahawa nama, e-mel dan/atau nombor telefon pelanggan dimuat turun. Tiada data pembayaran atau kata laluan terjejas."),
 "Third-party server supporting booking systems accessed on 10 Dec: passport details, emails and contact numbers. No card or bank data.":
  ("支持订票系统的第三方服务器于12月10日遭访问：护照资料、电邮及联络号码。不涉及银行卡或银行资料。", "Pelayan pihak ketiga yang menyokong sistem tempahan diakses pada 10 Dis: butiran pasport, e-mel dan nombor hubungan. Tiada data kad atau bank."),
 "Yotpo confirmed on 13 Dec that a third party downloaded merchant data: names, emails, mobile numbers and order details. No payment data held.":
  ("Yotpo于12月13日确认，第三方下载了商家数据：姓名、电邮、手机号码及订单资料。未存有付款资料。", "Yotpo mengesahkan pada 13 Dis bahawa pihak ketiga memuat turun data peniaga: nama, e-mel, nombor telefon bimbit dan butiran pesanan. Tiada data pembayaran disimpan."),
 "Cloud storage accessed, flagged by internal alert on 4 Dec. Names, partial NRIC, contact details and transaction records; download not ruled out.":
  ("云端存储遭访问，12月4日由内部警报发现。涉及姓名、部分身份证号码、联络资料及交易记录；不排除已被下载。", "Storan awan diakses, dikesan melalui amaran dalaman pada 4 Dis. Nama, NRIC separa, butiran hubungan dan rekod transaksi; muat turun tidak diketepikan."),
 "Unauthorised access on certain servers detected 16 Dec; servers isolated. Still establishing whether personal data stored on them was accessed.":
  ("12月16日发现部分服务器遭未经授权访问；服务器已隔离。仍在确定其中的个人资料是否遭访问。", "Akses tanpa kebenaran pada beberapa pelayan dikesan 16 Dis; pelayan diasingkan. Masih menentukan sama ada data peribadi di dalamnya diakses."),
 "Alerted by Yotpo on 11 Dec: customer emails and, where held, names, phone numbers and order details compromised. Own website, stores and systems not affected.":
  ("12月11日接获Yotpo通知：顾客电邮，以及（如有存储）姓名、电话号码及订单资料遭泄露。本身网站、门店及系统未受影响。", "Dimaklumkan oleh Yotpo pada 11 Dis: e-mel pelanggan dan, jika disimpan, nama, nombor telefon dan butiran pesanan terjejas. Laman web, kedai dan sistem sendiri tidak terjejas."),
 "Company WhatsApp account taken over and used to send customers a message with a ZIP file. Account since recovered; customer data impact not stated.":
  ("公司WhatsApp账户被盗用，向顾客发送附有ZIP文件的信息。账户已恢复；未说明顾客资料是否受影响。", "Akaun WhatsApp syarikat diambil alih dan digunakan untuk menghantar mesej dengan fail ZIP kepada pelanggan. Akaun telah dipulihkan; kesan terhadap data pelanggan tidak dinyatakan."),
 '"Irregular activity" detected 2 Dec, later linked to a cybersecurity incident; platform taken offline. Consumer business and Amaze card to close 31 Jan 2027. Company says no customer funds or personal data compromised.':
  ("12月2日发现“异常活动”，后来证实与网络安全事件有关；平台下线。消费者业务及Amaze卡将于2027年1月31日停止。公司表示顾客资金或个人资料未受影响。",
   '"Aktiviti luar biasa" dikesan 2 Dis, kemudian dikaitkan dengan insiden keselamatan siber; platform ditutup. Perniagaan pengguna dan kad Amaze akan ditutup pada 31 Jan 2027. Syarikat berkata tiada dana atau data peribadi pelanggan terjejas.'),
 "Unauthorised access found 15 Dec. Personal data, plus linked account balances, transactions, account numbers and masked card numbers for former expense-tracker users. No passwords.":
  ("12月15日发现未经授权访问。涉及个人资料，以及前记账功能用户的关联账户余额、交易、账号及部分隐藏的卡号。不涉及密码。", "Akses tanpa kebenaran ditemui 15 Dis. Data peribadi, serta baki akaun berpaut, transaksi, nombor akaun dan nombor kad bertopeng bagi bekas pengguna penjejak perbelanjaan. Tiada kata laluan."),
 "Notified by Yotpo on 14 Dec: reviewers' first names and surname initial, emails, country, reviews, ratings, order numbers and dates downloaded. No payment data or passwords.":
  ("12月14日接获Yotpo通知：评论者的名字和姓氏首字母、电邮、国家、评论、评分、订单号码及日期被下载。不涉及付款资料或密码。", "Dimaklumkan oleh Yotpo pada 14 Dis: nama pertama dan huruf awal nama keluarga pengulas, e-mel, negara, ulasan, penarafan, nombor dan tarikh pesanan dimuat turun. Tiada data pembayaran atau kata laluan."),
 "Emailed customers on 20 Dec: a third party accessed systems run by its Swiss head office in early Dec and exported data incl. names, phones, emails and partial ID numbers. No passwords or bank details.":
  ("12月20日电邮通知顾客：第三方于12月初访问其瑞士总部管理的系统，并导出姓名、电话、电邮及部分身份号码等资料。不涉及密码或银行资料。", "Menghantar e-mel kepada pelanggan pada 20 Dis: pihak ketiga mengakses sistem yang dikendalikan ibu pejabat Switzerland pada awal Dis dan mengeksport data termasuk nama, telefon, e-mel dan nombor ID separa. Tiada kata laluan atau butiran bank."),
 "Irregularities around 12 Dec pointed to unauthorised access to IT systems; findings on 17 Dec confirmed app-related and app user information was extracted. Whether customers' personal data was included is still being established.":
  ("12月12日左右的异常显示IT系统遭未经授权访问；12月17日的调查结果确认应用相关资料及应用用户资料被窃取。顾客个人资料是否包括在内仍在确定中。", "Ketidakaturan sekitar 12 Dis menunjukkan akses tanpa kebenaran ke sistem IT; dapatan pada 17 Dis mengesahkan maklumat berkaitan aplikasi dan pengguna aplikasi dicuri. Sama ada data peribadi pelanggan termasuk masih ditentukan."),
 "Unauthorised app access found 20 Dec; app taken offline 21 Dec, members emailed 22 Dec. Names, emails and mobile numbers accessed; eCapitaVouchers redeemed from some accounts, balances being restored. No card data or credentials affected.":
  ("12月20日发现应用遭未经授权访问；应用于12月21日下线，12月22日电邮通知会员。姓名、电邮及手机号码遭访问；部分账户的eCapitaVouchers被兑换，余额正在恢复。不涉及银行卡资料或登录凭证。", "Akses tanpa kebenaran ke aplikasi ditemui 20 Dis; aplikasi ditutup 21 Dis, ahli dihantar e-mel 22 Dis. Nama, e-mel dan nombor telefon bimbit diakses; eCapitaVouchers ditebus daripada beberapa akaun, baki sedang dipulihkan. Tiada data kad atau kelayakan log masuk terjejas."),
 "CRM system accessed on three occasions in Aug&ndash;Sep via an Internet-facing feedback survey app, using a misused session key; found 22 Dec. Names, contact details, NRIC, age and chronic disease admin codes. Update of 30 Dec: ~246,000 of them also had Healthier SG data accessed (screening results, vaccinations, health goals). Clinical records not accessed.":
  ("客户关系管理（CRM）系统在8月至9月间经一个面向互联网的反馈调查应用、利用被滥用的会话密钥被访问三次；12月22日发现。涉及姓名、联络资料、身份证号码、年龄及慢性病行政代码。12月30日更新：其中约24万6000人的健康SG（Healthier SG）资料也被访问（健康检查结果、疫苗接种及健康目标）。临床记录未被访问。", "Sistem CRM diakses tiga kali pada Ogo&ndash;Sep melalui aplikasi tinjauan maklum balas yang terdedah ke Internet, menggunakan kunci sesi yang disalah guna; ditemui 22 Dis. Nama, butiran hubungan, NRIC, umur dan kod pentadbiran penyakit kronik. Kemas kini 30 Dis: kira-kira 246,000 daripada mereka turut mempunyai data Healthier SG yang diakses (keputusan saringan, vaksinasi, matlamat kesihatan). Rekod klinikal tidak diakses."),
 "Unauthorised access to an online services portal found 24 Dec; first disclosed 26 Dec. Names, phone numbers, encrypted NRIC and dates of birth possibly accessed. No evidence medical records or financial data were accessed; patient care unaffected. CSA, PDPC, police and MOH notified.":
  ("12月24日发现网上服务门户遭未经授权访问；12月26日首次披露。姓名、电话号码、加密身份证号码及出生日期可能遭访问。无证据显示医疗记录或财务资料被访问；病人护理未受影响。已通知网络安全局、PDPC、警方及卫生部。", "Akses tanpa kebenaran ke portal perkhidmatan dalam talian ditemui 24 Dis; mula didedahkan 26 Dis. Nama, nombor telefon, NRIC disulitkan dan tarikh lahir mungkin diakses. Tiada bukti rekod perubatan atau data kewangan diakses; penjagaan pesakit tidak terjejas. CSA, PDPC, polis dan MOH dimaklumkan."),
 "Emailed customers that a flaw in its hotel booking system was exploited on 22 Dec to view booking records: contact and guest names, emails, phones, nationality, hotel and stay dates and last four card digits. Flaw fixed; no passwords or full card numbers.":
  ("电邮通知顾客，其酒店预订系统的漏洞于12月22日被利用以查看预订记录：联系人及住客姓名、电邮、电话、国籍、酒店及住宿日期，以及银行卡最后四位数字。漏洞已修复；不涉及密码或完整卡号。", "Menghantar e-mel kepada pelanggan bahawa kelemahan dalam sistem tempahan hotelnya dieksploitasi pada 22 Dis untuk melihat rekod tempahan: nama hubungan dan tetamu, e-mel, telefon, kewarganegaraan, hotel dan tarikh penginapan serta empat digit terakhir kad. Kelemahan dibaiki; tiada kata laluan atau nombor kad penuh."),
 "Unusual activity on Web banking detected 24 Dec; access suspended. 138 customers had unauthorised transfers totalling S$227,000. MAS and CSA (30 Dec): weaknesses in its consumer internet banking authentication let the attacker start transactions and bypass second-factor authentication; checks at other key banks found no similar flaws. Weaknesses fixed and being tested before consumer internet banking resumes. Customers reimbursed; affected users must reset credentials at a branch.":
  ("12月24日发现网上银行出现异常活动；访问被暂停。138名顾客遭未经授权转账，共22万7000新元。金管局与网络安全局（12月30日）：其个人网上银行认证流程存在弱点，让攻击者得以发起交易并绕过第二重认证；对其他主要银行的检查未发现类似漏洞。弱点已修复，个人网上银行恢复前正进行测试。顾客已获偿还；受影响用户须到分行重设登录凭证。", "Aktiviti luar biasa pada perbankan web dikesan 24 Dis; akses digantung. 138 pelanggan mengalami pemindahan tanpa kebenaran berjumlah S$227,000. MAS dan CSA (30 Dis): kelemahan dalam pengesahan perbankan internet penggunanya membolehkan penyerang memulakan transaksi dan memintas pengesahan faktor kedua; semakan di bank utama lain tidak menemui kelemahan serupa. Kelemahan telah dibaiki dan sedang diuji sebelum perbankan internet pengguna disambung semula. Pelanggan telah dibayar balik; pengguna terjejas perlu menetapkan semula butiran log masuk di cawangan."),
 "An unauthorised party used the access of vendor Nightfall to download files from internal document storage on 24 Dec. Names, emails, broker account numbers, amounts invested or deposited, residency status, funding sources and account status. No access to client accounts, investments or cash found; no passwords or OTPs in the files.":
  ("未经授权方利用供应商Nightfall的访问权限，于12月24日从内部文件存储下载文件。涉及姓名、电邮、经纪账号、投资或存入金额、居民身份、资金来源及账户状态。未发现客户账户、投资或现金遭访问；文件中无密码或一次性密码。", "Pihak tanpa kebenaran menggunakan akses vendor Nightfall untuk memuat turun fail daripada storan dokumen dalaman pada 24 Dis. Nama, e-mel, nombor akaun broker, jumlah dilabur atau didepositkan, status kediaman, sumber dana dan status akaun. Tiada akses ke akaun pelanggan, pelaburan atau wang tunai ditemui; tiada kata laluan atau OTP dalam fail."),
 "A letter to learners says a third-party provider&rsquo;s employee account was accessed without authorisation and copies of database backups, logs and support documents may have been taken: learners&rsquo; names and course details. LearningHub&rsquo;s own systems not involved. Confirmed it reported the incident to PDPC; investigating.":
  ("致学员的信函指出，第三方服务商一名员工的账户遭未经授权访问，数据库备份、日志及支持文件的副本可能被取走：涉及学员姓名及课程资料。LearningHub本身系统未受影响。已确认向PDPC报告事件；调查中。", "Surat kepada pelajar menyatakan akaun pekerja penyedia pihak ketiga diakses tanpa kebenaran dan salinan sandaran pangkalan data, log dan dokumen sokongan mungkin telah diambil: nama pelajar dan butiran kursus. Sistem LearningHub sendiri tidak terlibat. Mengesahkan ia telah melaporkan insiden kepada PDPC; sedang disiasat."),
 "A security review found unauthorised access to some group websites. Information submitted through website contact and feedback forms involved. Online booking, enquiry and feedback services down since 25 Dec; clinical operations and patient care continue. Authorities and affected people notified.":
  ("安全检查发现集团部分网站遭未经授权访问。涉及通过网站联络及反馈表格提交的资料。网上预约、查询及反馈服务自12月25日起暂停；临床运作及病人护理照常。已通知有关当局及受影响人士。", "Semakan keselamatan menemui akses tanpa kebenaran ke beberapa laman web kumpulan. Maklumat yang dihantar melalui borang hubungan dan maklum balas laman web terlibat. Perkhidmatan tempahan, pertanyaan dan maklum balas dalam talian terhenti sejak 25 Dis; operasi klinikal dan penjagaan pesakit diteruskan. Pihak berkuasa dan individu terjejas dimaklumkan."),
 "Travel agency (company WhatsApp account)": ("旅行社（公司WhatsApp账户）", "Agensi pelancongan (akaun WhatsApp syarikat)"),
 "Warned on Facebook on 27 Dec that spam WhatsApp messages titled &ldquo;Travel Agency Latest Deals&rdquo; with possibly malicious files were sent from its WhatsApp number; filed a police report over the suspected hijacking. Customer data impact not stated.":
  ("12月27日在脸书上警告，其WhatsApp号码发出标题为“Travel Agency Latest Deals”、附有可能含恶意文件的垃圾信息；已就疑似账户被盗用报警。未说明顾客资料是否受影响。",
   "Memberi amaran di Facebook pada 27 Dis bahawa mesej WhatsApp spam bertajuk &ldquo;Travel Agency Latest Deals&rdquo; dengan fail yang mungkin berniat jahat dihantar daripada nombor WhatsAppnya; laporan polis dibuat atas syak akaun dirampas. Kesan terhadap data pelanggan tidak dinyatakan."),
 "Lottery &amp; betting operator (owned by the Tote Board)": ("彩票与博彩业者（新加坡赛马博彩管理局属下）", "Pengendali loteri &amp; pertaruhan (milik Tote Board)"),
 "Customer identity-verification system (branch and video-call sign-ups) accessed; found 26 Dec. Names, ID numbers, addresses, dates of birth and nationalities, plus ~500 verification documents. Singpass users unaffected; no evidence betting accounts, passwords or balances were compromised. Customers to be emailed 30 Dec.":
  ("顾客身份验证系统（门店及视频通话登记）遭访问；12月26日发现。涉及姓名、身份号码、地址、出生日期及国籍，另有约500份验证文件。使用Singpass的顾客不受影响；无证据显示投注账户、密码或余额受影响。将于12月30日电邮通知顾客。",
   "Sistem pengesahan identiti pelanggan (pendaftaran di cawangan dan melalui panggilan video) diakses; ditemui 26 Dis. Nama, nombor ID, alamat, tarikh lahir dan kewarganegaraan, serta ~500 dokumen pengesahan. Pengguna Singpass tidak terjejas; tiada bukti akaun pertaruhan, kata laluan atau baki terjejas. Pelanggan akan dimaklumkan melalui e-mel pada 30 Dis."),
 # page 2
 "THE SCALE &amp;": ("规模与", "SKALA &amp;"),
 "THE BUILD-UP": ("演变", "PERKEMBANGAN"),
 "How the counts compare, and the 18 incidents that came before December, five of them made public through PDPC decisions.":
  ("各数字的比较，以及12月之前的18宗事件，其中五宗经个人资料保护委员会（PDPC）裁决公开。",
   "Perbandingan jumlah, dan 18 insiden sebelum Disember, lima daripadanya didedahkan melalui keputusan PDPC."),
 "LARGEST DISCLOSED COUNTS": ("最大披露数字", "JUMLAH TERBESAR DIDEDAHKAN"),
 "Organisation-reported counts on a linear scale. Records are not unique individuals; one person may appear in several breaches.":
  ("机构公布的数字，按线性比例显示。记录不等于个人；同一人可能出现在多宗事件中。", "Jumlah yang dilaporkan organisasi pada skala linear. Rekod bukan individu unik; seseorang mungkin muncul dalam beberapa pencerobohan."),
 "DECEMBER PATTERN": ("十二月规律", "CORAK DISEMBER"),
 "December disclosures involved NRIC, passport or other identity numbers.": ("十二月的披露涉及身份证、护照或其他身份号码。", "Pendedahan Disember melibatkan nombor NRIC, pasport atau nombor pengenalan lain."),
 "Changi, Azalea, UOB-Kay Hian, Zero1, Secura Group (shareholder ID numbers), James Cook University, Chan Brothers, MyRepublic, Drinkies.sg (partial NRIC), Rolex Singapore (partial ID numbers), NHG Health, Mount Alvernia Hospital (encrypted NRIC), Singapore Pools, Advancer Global (personal identification details), NTUC Health, the Singapore Police Force and MHC Medical Network. Identity data can't be reset like a password, so expect it to resurface in scams. January so far: 1 of 3 (PEM Confinement Nanny Agency).":
  ("樟宜、Azalea、UOB-Kay Hian、Zero1、Secura Group（股东身份号码）、James Cook University、Chan Brothers、MyRepublic、Drinkies.sg（部分身份证号码）、Rolex Singapore（部分身份号码）、NHG Health、Mount Alvernia Hospital（加密身份证号码）、Singapore Pools、Advancer Global（个人身份资料）、NTUC Health、Singapore Police Force及MHC Medical Network。身份资料无法像密码一样重设，预料会在诈骗中再次出现。一月至今：3宗中有1宗（PEM Confinement Nanny Agency）。",
   "Changi, Azalea, UOB-Kay Hian, Zero1, Secura Group (nombor ID pemegang saham), James Cook University, Chan Brothers, MyRepublic, Drinkies.sg (NRIC separa), Rolex Singapore (nombor ID separa), NHG Health, Mount Alvernia Hospital (NRIC disulitkan), Singapore Pools, Advancer Global (butiran pengenalan diri), NTUC Health, Singapore Police Force dan MHC Medical Network. Data pengenalan tidak boleh ditukar seperti kata laluan, jadi ia dijangka muncul semula dalam penipuan. Januari setakat ini: 1 daripada 3 (PEM Confinement Nanny Agency)."),
 "OCTOBER &ndash; NOVEMBER": ("十月 &ndash; 十一月", "OKTOBER &ndash; NOVEMBER"),
 "Healthcare (Alliance Healthcare)": ("医疗（Alliance Healthcare）", "Penjagaan kesihatan (Alliance Healthcare)"),
 "Membership database: names, personal ID, contact and policy details potentially exposed.": ("会员数据库：姓名、个人身份号码、联络及保单资料可能外泄。", "Pangkalan data keahlian: nama, ID peribadi, butiran hubungan dan polisi mungkin terdedah."),
 "Credit &amp; charge card issuer": ("信用卡与签账卡发行商", "Pengeluar kad kredit &amp; caj"),
 "Disclosed via PDPC undertaking. Card system APIs left exposed were exploited on 19 Feb: names, ID/passport numbers, contacts, birth dates; for some, income and full card numbers (no CVV).":
  ("经PDPC承诺书披露。暴露在外的发卡系统API于2月19日被利用：姓名、身份证／护照号码、联络资料、出生日期；部分人还涉及收入及完整卡号（无CVV）。", "Didedahkan melalui aku janji PDPC. API sistem kad yang terdedah dieksploitasi pada 19 Feb: nama, nombor ID/pasport, butiran hubungan, tarikh lahir; bagi sesetengah, pendapatan dan nombor kad penuh (tanpa CVV)."),
 "Personal finance portal": ("个人理财网站", "Portal kewangan peribadi"),
 "Internal IT systems breached; Singapore and Hong Kong customers' data impacted.": ("内部IT系统遭入侵；新加坡和香港顾客的资料受影响。", "Sistem IT dalaman diceroboh; data pelanggan Singapura dan Hong Kong terjejas."),
 "Aviation": ("航空", "Penerbangan"),
 "Third-party access to Amadeus platform exposed booking records; SIA's own systems not compromised.": ("第三方入侵Amadeus平台，导致订票记录外泄；新航本身系统未受影响。", "Akses pihak ketiga ke platform Amadeus mendedahkan rekod tempahan; sistem SIA sendiri tidak terjejas."),
 "Telemedicine": ("远程医疗", "Teleperubatan"),
 "Unknown third party leaked customers' personal data; no clinical records affected.": ("不明第三方泄露顾客个人资料；临床记录未受影响。", "Pihak ketiga yang tidak dikenali membocorkan data peribadi pelanggan; rekod klinikal tidak terjejas."),
 "Telecommunications": ("电信", "Telekomunikasi"),
 "Discovered 30 Oct: names, ID card, contact details and addresses leaked; no card details.": ("10月30日发现：姓名、身份证、联络资料及地址外泄；无银行卡资料。", "Ditemui 30 Okt: nama, kad pengenalan, butiran hubungan dan alamat bocor; tiada butiran kad."),
 "Healthcare": ("医疗", "Penjagaan kesihatan"),
 "Migrant worker Primary Care Plan server: work pass holder records compromised.": ("客工基本医疗计划服务器：工作准证持有人记录遭泄露。", "Pelayan Pelan Penjagaan Primer pekerja asing: rekod pemegang pas kerja terjejas."),
 "Air cargo &amp; inflight catering": ("空运与机上餐饮", "Kargo udara &amp; katering dalam penerbangan"),
 "Tappee meal-ordering app breached at third-party vendor; SATS infrastructure not compromised.": ("第三方供应商的Tappee订餐应用遭入侵；SATS基础设施未受影响。", "Aplikasi pesanan makanan Tappee diceroboh di vendor pihak ketiga; infrastruktur SATS tidak terjejas."),
 "Media &amp; publishing": ("媒体与出版", "Media &amp; penerbitan"),
 "Five systems attacked, 9% of database affected: mostly emails, some names and addresses.": ("五个系统遭攻击，9%数据库受影响：主要为电邮，部分姓名和地址。", "Lima sistem diserang, 9% pangkalan data terjejas: kebanyakannya e-mel, sebahagian nama dan alamat."),
 "Social service agency": ("社会服务机构", "Agensi perkhidmatan sosial"),
 "CARA SG app: names, emails, phone numbers and membership IDs potentially exposed.": ("CARA SG应用：姓名、电邮、电话号码及会员编号可能外泄。", "Aplikasi CARA SG: nama, e-mel, nombor telefon dan ID keahlian mungkin terdedah."),
 "Teleconsultation and health screening systems hit; clinical records unaffected.": ("远程问诊及健康检查系统受影响；临床记录未受影响。", "Sistem perundingan jarak jauh dan saringan kesihatan terjejas; rekod klinikal tidak terjejas."),
 "Aged care agency": ("乐龄护理机构", "Agensi penjagaan warga emas"),
 "Advance Care Planning system: data of public health and community care staff exposed.": ("预先护理计划系统：公共医疗和社区护理人员的资料外泄。", "Sistem Perancangan Penjagaan Awal: data kakitangan kesihatan awam dan penjagaan komuniti terdedah."),
 "Apparel retailer": ("服装零售商", "Peruncit pakaian"),
 "Backend sales records system breached; customer data exposed, no card details.": ("后台销售记录系统遭入侵；顾客资料外泄，无银行卡资料。", "Sistem rekod jualan belakang diceroboh; data pelanggan terdedah, tiada butiran kad."),
 "Youth for Causes portal": ("Youth for Causes网站", "Portal Youth for Causes"),
 "Participants' names, dates of birth, contacts and schools affected.": ("参与者的姓名、出生日期、联络资料及学校受影响。", "Nama, tarikh lahir, butiran hubungan dan sekolah peserta terjejas."),
 "Recruitment agency": ("招聘公司", "Agensi pengambilan pekerja"),
 "Disclosed via PDPC undertaking. Ransomware encrypted, and likely exfiltrated, personal data on its server. Count not stated in public summary.":
  ("经PDPC承诺书披露。勒索软件加密并很可能窃取了其服务器上的个人资料。公开摘要未列出人数。", "Didedahkan melalui aku janji PDPC. Perisian tebusan menyulitkan, dan mungkin mencuri, data peribadi pada pelayannya. Jumlah tidak dinyatakan dalam ringkasan awam."),
 "Electronics &amp; furniture retailer":
  ("电器及家具零售商",
   "Peruncit elektronik &amp; perabot"),
 "Disclosed via PDPC decision. Ransomware in Sep 2022 entered via unpatched disaster recovery servers and encrypted 20 servers. Names, ID numbers, addresses and phone numbers of 941,513 customers, plus data of 5,459 staff, at risk; no evidence of exfiltration. Fined S$178,000.":
  ("经PDPC裁决披露。2022年9月，勒索软件经未修补的灾难恢复服务器入侵，加密了20台服务器。941,513名顾客的姓名、身份证号码、地址及电话号码，以及5,459名员工的资料面临风险；无证据显示资料被窃取。罚款17万8000新元。",
   "Didedahkan melalui keputusan PDPC. Perisian tebusan pada Sep 2022 masuk melalui pelayan pemulihan bencana yang tidak ditampal dan menyulitkan 20 pelayan. Nama, nombor pengenalan, alamat dan nombor telefon 941,513 pelanggan, serta data 5,459 kakitangan, berisiko; tiada bukti data dicuri. Didenda S$178,000."),
 "Audit &amp; accounting firm":
  ("审计及会计事务所",
   "Firma audit &amp; perakaunan"),
 "Disclosed via PDPC decision. Ransomware encrypted files on 18 Jan 2024, entering through a former employee&rsquo;s VPN account reactivated by mistake. Names, NRIC, passport and financial data of ~606,619 people at risk. Fined S$17,500.":
  ("经PDPC裁决披露。2024年1月18日，勒索软件经一名前员工被误重新启用的VPN账户入侵并加密文件。约606,619人的姓名、身份证、护照及财务资料面临风险。罚款1万7500新元。",
   "Didedahkan melalui keputusan PDPC. Perisian tebusan menyulitkan fail pada 18 Jan 2024, masuk melalui akaun VPN bekas pekerja yang diaktifkan semula secara tersilap. Nama, NRIC, pasport dan data kewangan ~606,619 orang berisiko. Didenda S$17,500."),
 "Disclosed via PDPC decision. In Jul 2023 an attacker used a compromised login from an overseas member firm and took files; monitoring alerts were dismissed for three days. NRIC/passport, contact, bank, salary and insurance data of up to 143,756 people. Fined S$247,000.":
  ("经PDPC裁决披露。2023年7月，攻击者利用一家海外成员事务所被盗用的登录账户入侵并窃取文件；监控警报连续三天被忽视。最多143,756人的身份证/护照、联系方式、银行、薪资及保险资料受影响。罚款24万7000新元。",
   "Didedahkan melalui keputusan PDPC. Pada Jul 2023 penyerang menggunakan log masuk yang dikompromi daripada firma ahli di luar negara dan mengambil fail; amaran pemantauan diabaikan selama tiga hari. Data NRIC/pasport, hubungan, bank, gaji dan insurans sehingga 143,756 orang. Didenda S$247,000."),
 "UPDATE": ("更新", "KEMAS KINI"),
 "Parcel locker network (IMDA subsidiary)":
  ("包裹储物柜网络（资讯通信媒体发展局子公司）",
   "Rangkaian loker bungkusan (anak syarikat IMDA)"),
 "Unauthorised access to its integration system, detected by its systems operation vendor on 28 Dec: 224 parcel transaction records and 50 driver records, with mobile numbers and emails. No payment details or other personal data exposed. Portal disabled; PDPC informed; investigating with IMDA.":
  ("其整合系统遭未经授权访问，于12月28日由系统运营供应商发现：224条包裹交易记录和50条司机记录，涉及手机号码和电邮。没有付款资料或其他个人资料外泄。相关门户已停用；已通知个人资料保护委员会；正与资讯通信媒体发展局调查。",
   "Akses tanpa kebenaran ke sistem integrasinya, dikesan oleh vendor operasi sistemnya pada 28 Dis: 224 rekod transaksi bungkusan dan 50 rekod pemandu, dengan nombor telefon bimbit dan e-mel. Tiada butiran pembayaran atau data peribadi lain terdedah. Portal dinyahdayakan; PDPC dimaklumkan; menyiasat bersama IMDA."),
 "Telecommunications operator (via a third-party support system)":
  ("电信业者（经第三方客服系统）",
   "Pengendali telekomunikasi (melalui sistem sokongan pihak ketiga)"),
 "Vendor-run customer support system accessed on 14 Dec: names, NRIC/FIN, phone and email of past and present mobile customers; under 20 uploaded documents leaked. Update (28 Dec): the vendor also held old records of 18,450 broadband-only customers (names, emails, phones; NRIC for 4). Mobile count not given. No payment data or passwords.":
  ("由供应商运营的客服系统于12月14日遭访问：现有及前流动服务顾客的姓名、身份证／准证号码、电话及电邮；少于20份上传文件外泄。更新（12月28日）：该供应商也存有18,450名只订购宽频顾客的旧记录（姓名、电邮、电话；其中4人涉及身份证号码）。流动服务受影响人数未公布。不涉及付款资料或密码。",
   "Sistem sokongan pelanggan yang dikendalikan vendor diakses pada 14 Dis: nama, NRIC/FIN, telefon dan e-mel pelanggan mudah alih lama dan semasa; kurang 20 dokumen yang dimuat naik bocor. Kemas kini (28 Dis): vendor itu juga menyimpan rekod lama 18,450 pelanggan jalur lebar sahaja (nama, e-mel, telefon; NRIC bagi 4 orang). Jumlah pelanggan mudah alih tidak dinyatakan. Tiada data pembayaran atau kata laluan."),
 "Unauthorised access to one of its business applications, which was shut down and isolated. Laboratory, finance and sample storage systems do not appear affected; whether data was compromised is under investigation. The Straits Times (31 Dec): data said to be Cordlife&rsquo;s was offered for sale online on 27 Dec by the seller linked to the Action for AIDS listing; the seller&rsquo;s claims are unverified.":
  ("其中一个业务应用程序遭未经授权访问，该应用程序已关闭并隔离。实验室、财务及样本储存系统似乎未受影响；资料是否外泄仍在调查中。《海峡时报》（12月31日）：据称属于Cordlife的资料于12月27日被与Action for AIDS资料兜售有关的卖家在网上出售；卖家的说法未经证实。",
   "Akses tanpa kebenaran ke salah satu aplikasi perniagaannya, yang telah ditutup dan diasingkan. Sistem makmal, kewangan dan penyimpanan sampel nampaknya tidak terjejas; sama ada data terjejas masih disiasat. The Straits Times (31 Dis): data yang didakwa milik Cordlife ditawarkan untuk dijual dalam talian pada 27 Dis oleh penjual yang dikaitkan dengan penyenaraian Action for AIDS; dakwaan penjual belum disahkan."),
 "Healthcare benefits administrator (for Income Insurance)":
  ("医疗福利管理公司（为Income Insurance服务）",
   "Pentadbir faedah penjagaan kesihatan (untuk Income Insurance)"),
 "Unauthorised access to some administrative applications used to manage members&rsquo; healthcare benefits, found and contained on 24 Dec. Income Insurance says policyholders&rsquo; names, NRIC, contacts, bank account numbers, claims, diagnoses and clinic names may be exposed; its own systems were not compromised. PDPC notified.":
  ("用于管理会员医疗福利的部分行政应用程序遭未经授权访问，于12月24日发现并控制。Income Insurance表示，保单持有人的姓名、身份证号码、联络资料、银行账户号码、索赔、诊断及诊所名称可能外泄；其本身系统未受入侵。已通知个人资料保护委员会。",
   "Akses tanpa kebenaran ke beberapa aplikasi pentadbiran yang digunakan untuk mengurus faedah penjagaan kesihatan ahli, dikesan dan dibendung pada 24 Dis. Income Insurance berkata nama, NRIC, butiran hubungan, nombor akaun bank, tuntutan, diagnosis dan nama klinik pemegang polisi mungkin terdedah; sistemnya sendiri tidak terjejas. PDPC dimaklumkan."),
 "Cord blood &amp; stem cell bank (SGX-listed)": ("脐带血及干细胞库（新交所上市）", "Bank darah tali pusat &amp; sel stem (tersenarai di SGX)"),
 "A ransom email on 28 Dec claimed client data was taken from its testing registration system. Update (31 Dec): about 2,100 clients have potentially identifiable data (mobile numbers or emails) in that system, with HIV and STI test results and sexual health details; names and NRIC are not collected. Number actually affected not established. Police report lodged; CDA notified; contact collection paused.":
  ("12月28日一封勒索电邮声称已从其检测登记系统窃取客户资料。更新（12月31日）：该系统中约有2,100名客户存有可能识别身份的资料（手机号码或电邮），以及艾滋病毒和性病检测结果与性健康资料；该机构不收集姓名和身份证号码。实际受影响人数尚未确定。已报警；已通知传染病机构；暂停收集联络资料。",
   "E-mel tebusan pada 28 Dis mendakwa data pelanggan diambil daripada sistem pendaftaran ujiannya. Kemas kini (31 Dis): kira-kira 2,100 pelanggan mempunyai data yang mungkin boleh mengenal pasti (nombor telefon bimbit atau e-mel) dalam sistem itu, bersama keputusan ujian HIV dan STI serta butiran kesihatan seksual; nama dan NRIC tidak dikumpul. Jumlah sebenar yang terjejas belum ditentukan. Laporan polis dibuat; CDA dimaklumkan; pengumpulan maklumat hubungan digantung."),
 "Number affected not established": ("受影响人数尚未确定", "Jumlah terjejas belum ditentukan"),
 "Added Thomson Medical (disclosed 30 Dec). The private hospital group was alerted to unauthorised access to its IT systems; the data involved and the number affected are not yet known. Hospital operations and patient care unaffected; authorities informed; still under investigation. Now 58 organisations.":
  ("新增Thomson Medical（12月30日披露）。这家私人医院集团获悉其IT系统遭未经授权访问；涉及的资料及受影响人数尚未公布。医院运作及病人护理未受影响；已通知有关当局；仍在调查中。现共58家机构。",
   "Ditambah Thomson Medical (didedahkan 30 Dis). Kumpulan hospital swasta itu dimaklumkan tentang akses tanpa kebenaran ke sistem ITnya; data yang terlibat dan jumlah yang terjejas belum diketahui. Operasi hospital dan penjagaan pesakit tidak terjejas; pihak berkuasa dimaklumkan; masih disiasat. Kini 58 organisasi."),
 "Eldercare &amp; nursing homes (social enterprise)": ("乐龄护理及疗养院（社会企业）", "Penjagaan warga emas &amp; rumah jagaan (perusahaan sosial)"),
 "Unauthorised access to the visitor management system used for site access and registration at six nursing homes (with co-located day rehab and senior care centres); aware since 18 Dec. Names, NRIC, phone numbers and dates of birth of clients, visitors and staff may be exposed. System separate from care systems; no clinical, medical or financial records held. Self-registration portal offline; MOH, CSA and PDPC notified.":
  ("六家疗养院（及同址的日间康复中心和乐龄护理中心）用于出入及登记的访客管理系统遭未经授权访问；12月18日起已知悉。客户、访客及员工的姓名、身份证号码、电话号码及出生日期可能外泄。该系统与护理系统分开，不存储临床、医疗或财务记录。自助登记网站已下线；已通知卫生部、网络安全局及个人资料保护委员会。",
   "Akses tanpa kebenaran ke sistem pengurusan pelawat yang digunakan untuk akses tapak dan pendaftaran di enam rumah jagaan (bersama pusat pemulihan harian dan pusat jagaan warga emas di lokasi sama); diketahui sejak 18 Dis. Nama, NRIC, nombor telefon dan tarikh lahir pelanggan, pelawat dan kakitangan mungkin terdedah. Sistem berasingan daripada sistem penjagaan; tiada rekod klinikal, perubatan atau kewangan disimpan. Portal pendaftaran sendiri ditutup; MOH, CSA dan PDPC dimaklumkan."),
 "individuals": ("人", "individu"),
 "Staffing &amp; facilities management (SGX-listed)":
  ("人力派遣与设施管理（新交所上市）", "Perkhidmatan tenaga kerja &amp; pengurusan kemudahan (tersenarai di SGX)"),
 "An unauthorised third party accessed its enterprise resource planning, facilities management dashboard and time management systems; detected 26 Dec. Names, personal identification, contact and bank details of employees and customers may be affected. Operations not significantly affected; accounting and financial reporting systems unaffected. Police and PDPC notified.":
  ("未经授权的第三方访问了其企业资源规划系统、设施管理仪表板及考勤管理系统；12月26日发现。员工和客户的姓名、个人身份资料、联络资料及银行资料可能受影响。业务运作未受重大影响；会计及财务报告系统未受影响。已通知警方和个人资料保护委员会。",
   "Pihak ketiga tanpa kebenaran mengakses sistem perancangan sumber perusahaan, papan pemuka pengurusan kemudahan dan sistem pengurusan masanya; dikesan 26 Dis. Nama, butiran pengenalan diri, butiran hubungan dan butiran bank pekerja dan pelanggan mungkin terjejas. Operasi tidak terjejas dengan ketara; sistem perakaunan dan laporan kewangan tidak terjejas. Polis dan PDPC dimaklumkan."),
 "&middot; Continued: organisations affected, by sector &rarr;": ("&middot; 续：受影响机构（按行业）&rarr;", "&middot; Bersambung: organisasi terjejas, mengikut sektor &rarr;"),
 # page 3
 "AFFECTED,": ("受影响机构，", "TERJEJAS,"),
 "BY SECTOR": ("按行业分", "MENGIKUT SEKTOR"),
 "STRAITS OF JOHOR": ("柔佛海峡", "SELAT JOHOR"),
 "SINGAPORE STRAIT": ("新加坡海峡", "SELAT SINGAPURA"),
 "Pulau Ubin": ("乌敏岛", "Pulau Ubin"), "Pulau Tekong": ("德光岛", "Pulau Tekong"),
 "Digital platforms": ("数码平台", "Platform digital"),
 "Healthcare &amp; care": ("医疗与护理", "Kesihatan &amp; penjagaan"),
 "Financial services": ("金融服务", "Kewangan"),
 "Telcos &amp; media": ("电信与媒体", "Telko &amp; media"),
 "Education &amp; NGOs": ("教育与非政府组织", "Pendidikan &amp; NGO"),
 "Retail, F&amp;B &amp; brands": ("零售、餐饮与品牌", "Runcit, F&amp;B &amp; jenama"),
 "Aviation &amp; transport": ("航空与交通", "Penerbangan &amp; pengangkutan"),
 "Business services": ("商业服务", "Perniagaan"),
 "Private hospital group (SGX-listed)":
  ("私人医院集团（新交所上市）",
   "Kumpulan hospital swasta (tersenarai di SGX)"),
 "Alerted to unauthorised access to its IT systems; disclosed in a statement and SGX filing late on 30 Dec. When it happened, what data was involved and how many people are affected not yet stated. Hospital operations and patient care unaffected. Authorities informed; investigation under way.":
  ("获悉其IT系统遭未经授权访问；于12月30日深夜通过声明及新交所文件披露。事件发生时间、涉及资料及受影响人数尚未公布。医院运作及病人护理未受影响。已通知有关当局；调查正在进行。",
   "Dimaklumkan tentang akses tanpa kebenaran ke sistem ITnya; didedahkan melalui kenyataan dan pemfailan SGX lewat 30 Dis. Bila ia berlaku, data yang terlibat dan jumlah yang terjejas belum dinyatakan. Operasi hospital dan penjagaan pesakit tidak terjejas. Pihak berkuasa dimaklumkan; siasatan sedang dijalankan."),
 "Police e-services EDDIES &amp; SONAR (via system vendor)":
  ("警察电子服务EDDIES及SONAR（经系统供应商）",
   "E-perkhidmatan polis EDDIES &amp; SONAR (melalui vendor sistem)"),
 "A vendor&rsquo;s misconfiguration let unauthorised parties access two police e-services; detected 26 Dec after an unusually high volume of requests. EDDIES (accessed 5 Oct and 3, 25 and 26 Dec): names, NRIC/FIN, dates of birth, driving licence details and driving records. SONAR (25&ndash;26 Dec): names, dates of birth, NRIC, emails and company addresses. Flaw fixed; affected people contacted by email and SMS.":
  ("供应商的配置错误导致未经授权者访问两项警察电子服务；12月26日因请求量异常偏高而被发现。EDDIES（10月5日及12月3、25、26日遭访问）：姓名、身份证/准证号码、出生日期、驾照资料及驾驶记录。SONAR（12月25至26日）：姓名、出生日期、身份证号码、电邮及公司地址。漏洞已修复；警方以电邮及短信联系受影响者。",
   "Salah konfigurasi vendor membolehkan pihak tanpa kebenaran mengakses dua e-perkhidmatan polis; dikesan 26 Dis selepas jumlah permintaan yang luar biasa tinggi. EDDIES (diakses 5 Okt dan 3, 25 serta 26 Dis): nama, NRIC/FIN, tarikh lahir, butiran lesen memandu dan rekod pemanduan. SONAR (25&ndash;26 Dis): nama, tarikh lahir, NRIC, e-mel dan alamat syarikat. Kelemahan dibaiki; mereka yang terjejas dihubungi melalui e-mel dan SMS."),
 "Government":
  ("政府",
   "Kerajaan"),
 "Travel &amp; hospitality": ("旅游与酒店", "Pelancongan &amp; hospitaliti"),
 "Zones group organisations by sector; they do not show where incidents happened.": ("区块按行业归类机构，不代表事件发生地点。", "Zon mengumpulkan organisasi mengikut sektor; ia tidak menunjukkan lokasi insiden."),
 "In a CII sector": ("属关键信息基础设施行业", "Dalam sektor CII"),
 "Name": ("名称", "Nama"),
 "Added this update": ("本次更新新增", "Ditambah dalam kemas kini ini"),
 "BY ORGANISATION TYPE": ("按机构类型", "MENGIKUT JENIS ORGANISASI"),
 "Large enterprise / MNC": ("大企业／跨国公司", "Syarikat besar / MNC"),
 "SME": ("中小企业", "PKS"),
 "Start-up": ("初创企业", "Syarikat permulaan"),
 "Public sector": ("公共部门", "Sektor awam"),
 "Non-profit": ("非营利组织", "Bukan untung"),
 "SME: annual revenue up to S$100M or up to 200 staff (Enterprise Singapore). Size is estimated where not published: Alliance Medinet, Minmed, iChange, Zero1, The Assembly Place, Secura Group, MyRepublic, Chan Brothers, JCU Singapore, DCS Card Centre, GMP Recruitment, NTUC LearningHub, CTC Travel, Advancer Global, KLP LLP, Cordlife, MHC Medical, SG Counselling and PEM Confinement.":
  ("中小企业：年营业额不超过1亿新元或员工不超过200人（新加坡企业发展局）。未公布规模者为估计：Alliance Medinet、Minmed、iChange、Zero1、The Assembly Place、Secura Group、MyRepublic、Chan Brothers、JCU Singapore、DCS Card Centre、GMP Recruitment、NTUC LearningHub、CTC Travel、Advancer Global、KLP LLP、Cordlife、MHC Medical、SG Counselling及PEM Confinement。",
   "PKS: hasil tahunan sehingga S$100 juta atau sehingga 200 kakitangan (Enterprise Singapore). Saiz dianggarkan jika tidak diterbitkan: Alliance Medinet, Minmed, iChange, Zero1, The Assembly Place, Secura Group, MyRepublic, Chan Brothers, JCU Singapore, DCS Card Centre, GMP Recruitment, NTUC LearningHub, CTC Travel, Advancer Global, KLP LLP, Cordlife, MHC Medical, SG Counselling dan PEM Confinement."),
 "CRITICAL INFORMATION INFRASTRUCTURE": ("关键信息基础设施", "INFRASTRUKTUR MAKLUMAT KRITIKAL"),
 "organisations operate in CII sectors: aviation, land transport, healthcare, telecoms, media, banking &amp; finance, and government.":
  ("家机构属关键信息基础设施（CII）行业：航空、陆路交通、医疗、电信、媒体、银行与金融及政府。",
   "organisasi beroperasi dalam sektor CII: penerbangan, pengangkutan darat, penjagaan kesihatan, telekomunikasi, media, perbankan &amp; kewangan, serta kerajaan."),
 "reported any operational technology (OT) impact. Every one of these incidents hit IT systems such as booking platforms, CRM and customer databases.":
  ("家报告运营技术（OT）受影响。所有事件都影响IT系统，例如预订平台、CRM及顾客数据库。", "melaporkan sebarang kesan teknologi operasi (OT). Setiap insiden ini melibatkan sistem IT seperti platform tempahan, CRM dan pangkalan data pelanggan."),
 "Sector only. Which organisations are formally designated as CII owners is not public.": ("仅指行业。哪些机构被正式列为CII拥有者并未公开。", "Sektor sahaja. Organisasi yang ditetapkan secara rasmi sebagai pemilik CII tidak didedahkan kepada umum."),
 "Customer experience platform (SGX Catalist-listed)":
  ("客户体验平台（新交所凯利板上市）", "Platform pengalaman pelanggan (tersenarai di SGX Catalist)"),
 'Unauthorised access to some group systems, which began on 30 Dec: servers running an older version of its contact centre platform and a cloud account. Personal data and system credentials were copied. Two customers known so far to be affected have been notified. Several servers taken offline and exposed credentials being replaced; investigation with its cloud provider at an early stage.':
  ("部分集团系统遭未经授权访问，始于12月30日：涉及运行旧版联络中心平台的服务器及一个云端账户。个人资料和系统凭证被复制。已通知目前所知受影响的两名客户。数台服务器已下线，外泄的凭证正在更换；与云服务供应商的调查处于初期阶段。",
   "Akses tanpa kebenaran ke beberapa sistem kumpulan, bermula pada 30 Dis: pelayan yang menjalankan versi lama platform pusat hubungannya dan satu akaun awan. Data peribadi dan bukti kelayakan sistem telah disalin. Dua pelanggan yang setakat ini diketahui terjejas telah dimaklumkan. Beberapa pelayan diputuskan dan bukti kelayakan yang terdedah sedang diganti; siasatan bersama penyedia awannya di peringkat awal."),
 'AI note-taking platform (Asia-Pacific HQ in Singapore)':
  ('AI笔记平台（亚太总部设在新加坡）',
   'Platform pengambilan nota AI (ibu pejabat Asia Pasifik di Singapura)'),
 'Found potential unauthorised activity in a limited part of its AWS cloud storage on 15 Dec; recordings, transcriptions and AI summaries of some customers were accessed. Access shut down and remediated; law enforcement notified and independent experts engaged. No evidence the data has been misused. Affected customers being told by email from 31 Dec; devices and operations unaffected.':
  ('12月15日发现其AWS云端存储的有限部分出现疑似未经授权活动；部分客户的录音、转录文本和AI摘要遭访问。已切断访问并完成补救；已通知执法机构并聘请独立专家。目前没有证据显示数据遭滥用。自12月31日起以电邮通知受影响客户；设备及运营未受影响。',
   'Menemui aktiviti tanpa kebenaran yang disyaki dalam sebahagian terhad storan awan AWS miliknya pada 15 Dis; rakaman, transkripsi dan ringkasan AI sebilangan pelanggan telah diakses. Akses telah disekat dan dipulihkan; pihak penguat kuasa undang-undang dimaklumkan dan pakar bebas dilantik. Tiada bukti data itu telah disalah guna. Pelanggan terjejas dimaklumkan melalui e-mel mulai 31 Dis; peranti dan operasi tidak terjejas.'),
 'Counselling &amp; mental health services':
  ('心理辅导与心理健康服务',
   'Perkhidmatan kaunseling &amp; kesihatan mental'),
 'An unauthorised party accessed Mindlistic, the third-party platform it uses for client registration and appointment booking, on 28 Dec; found the next day. Data was offered for sale on a dark web forum on 29 Dec with a US$50,000 ransom demand, which it did not pay, on police and CSA advice. Mostly emails; for 877 clients also names, phone numbers, birth dates, counselling profiles and appointment records; for 780, registration forms or counselling session records. Platform taken offline; core IT system unaffected; clients notified 1 Jan.':
  ('12月28日，未经授权者访问了其用于客户登记和预约的第三方平台Mindlistic；次日发现。数据于12月29日在暗网论坛上出售，并附5万美元勒索要求；该中心依警方和网络安全局建议没有支付。受影响的多为电邮地址；其中877名客户还涉及姓名、电话号码、出生日期、辅导档案和预约记录；780名客户涉及登记表格或辅导会谈记录。平台已下线；核心IT系统未受影响；已于1月1日通知客户。',
   'Pihak tanpa kebenaran mengakses Mindlistic, platform pihak ketiga yang digunakannya untuk pendaftaran pelanggan dan tempahan temu janji, pada 28 Dis; dikesan keesokan harinya. Data ditawarkan untuk dijual di forum web gelap pada 29 Dis bersama tuntutan tebusan US$50,000, yang tidak dibayar atas nasihat polis dan CSA. Kebanyakannya e-mel; bagi 877 pelanggan juga nama, nombor telefon, tarikh lahir, profil kaunseling dan rekod temu janji; bagi 780, borang pendaftaran atau rekod sesi kaunseling. Platform dimatikan; sistem IT teras tidak terjejas; pelanggan dimaklumkan pada 1 Jan.'),
 'Plaud update (reported 1 Jan; found late): the files accessed in its AWS cloud storage were recordings, transcriptions and AI summaries of some customers; number not disclosed. Still 65 organisations.':
  ('Plaud更新（1月1日报道；较晚发现）：其AWS云端存储中遭访问的文件为部分客户的录音、转录文本和AI摘要；人数未披露。仍为65家机构。',
   'Kemas kini Plaud (dilaporkan 1 Jan; ditemui lewat): fail yang diakses dalam storan awan AWS miliknya ialah rakaman, transkripsi dan ringkasan AI sebilangan pelanggan; jumlah tidak didedahkan. Masih 65 organisasi.'),
 'Confinement nanny &amp; domestic helper agency':
  ('陪月保姆及家庭帮佣中介', 'Agensi pengasuh berpantang &amp; pembantu rumah'),
 'Emailed clients on 1 Jan that hackers had broken into its database and stolen client data. Data possibly involved: names, emails, phone numbers, NRIC numbers, home addresses and expected due dates. Bank account details not leaked; nanny and helper bookings unaffected. Police and PDPC notified; affected systems strengthened.':
  ('1月1日通过电邮告知客户，黑客入侵其数据库并窃取客户资料。可能涉及的资料：姓名、电邮、电话号码、身份证号码、住址和预产期。银行账户资料未外泄；陪月保姆和帮佣预约不受影响。已通知警方和个人资料保护委员会；受影响系统已加强。',
   'Memaklumkan pelanggan melalui e-mel pada 1 Jan bahawa penggodam telah menceroboh pangkalan datanya dan mencuri data pelanggan. Data yang mungkin terlibat: nama, e-mel, nombor telefon, nombor NRIC, alamat rumah dan tarikh jangka bersalin. Butiran akaun bank tidak bocor; tempahan pengasuh dan pembantu tidak terjejas. Polis dan PDPC dimaklumkan; sistem yang terjejas diperkukuh.'),
 'Public transport fare cards &amp; ticketing (LTA subsidiary)':
  ('公共交通车资卡及票务（陆路交通管理局子公司）', 'Kad tambang &amp; tiket pengangkutan awam (anak syarikat LTA)'),
 'Two separate incidents. Found 30 Dec: an unauthorised party accessed 10 customer accounts and tried to make transactions, which safeguards blocked; no funds lost; bank and card details masked. App suspended, restored 31 Dec, 11.30am. Found 31 Dec: about 12,600 photos of NSF concession cardholders (born 2006&ndash;2008) accessed through the concession card portal&rsquo;s photo preview between Sep and Nov; names, NRIC and payment details not accessed. Preview removed; authorities informed; investigating with LTA.':
  ('两起独立事件。12月30日发现：未经授权者访问了10个客户账户并试图进行交易，但被保障措施拦截；无资金损失；银行及卡资料已遮蔽。应用程序暂停，12月31日上午11时30分恢复。12月31日发现：9月至11月间，约1万2600张全职国民服役人员优惠卡持有人（2006至2008年出生）的照片经优惠卡申请网站的照片预览功能遭访问；姓名、身份证号码及付款资料未遭访问。预览功能已移除；已通知当局；正与陆路交通管理局调查。',
   'Dua insiden berasingan. Dikesan 30 Dis: pihak tanpa kebenaran mengakses 10 akaun pelanggan dan cuba membuat transaksi, yang disekat oleh langkah perlindungan; tiada dana hilang; butiran bank dan kad dilindungi. Aplikasi digantung, dipulihkan 31 Dis, 11.30 pagi. Dikesan 31 Dis: kira-kira 12,600 foto pemegang kad konsesi NSF (lahir 2006&ndash;2008) diakses melalui fungsi pratonton foto portal kad konsesi antara Sep dan Nov; nama, NRIC dan butiran pembayaran tidak diakses. Pratonton dibuang; pihak berkuasa dimaklumkan; disiasat bersama LTA.'),
 'Added SimplyGo (disclosed 2 Jan): 10 customer accounts accessed, with attempted transactions blocked and no funds lost, and about 12,600 NSF concession card photos accessed through a portal photo preview. Now 66 organisations.':
  ('新增SimplyGo（1月2日披露）：10个客户账户遭访问，企图进行的交易被拦截，无资金损失；约1万2600张全职国民服役人员优惠卡照片经网站照片预览功能遭访问。现为66家机构。',
   'Ditambah SimplyGo (didedahkan 2 Jan): 10 akaun pelanggan diakses, cubaan transaksi disekat dan tiada dana hilang, serta kira-kira 12,600 foto kad konsesi NSF diakses melalui pratonton foto portal. Kini 66 organisasi.'),
}

UI = {  # live-page banner (live.py)
 "en": ("Live page &middot; refreshed {s} SGT &middot; updated automatically when new Singapore disclosures are found"),
 "zh": ("实时页面 &middot; 更新于{s}（新加坡时间）&middot; 发现新的新加坡披露时自动更新"),
 "ms": ("Halaman langsung &middot; dikemas kini {s} &middot; dikemas kini secara automatik apabila ada pendedahan baharu"),
}

_missing = {}

def tr(t, lang):
    s = t.strip()
    if not s:
        return t
    r = rule(s, lang)
    if r is None and s in TR:
        r = TR[s][0 if lang == "zh" else 1]
    if r is None:
        # names and numbers stay as they are; flag only sentence-like English text
        if len(re.findall(r"\b[a-z]{3,}\b", s)) >= 3:
            _missing.setdefault(s, set()).add(lang)
        return t
    lead = t[: len(t) - len(t.lstrip())]
    trail = t[len(t.rstrip()):]
    return lead + r + trail

def translate(html, lang):
    if lang == "en":
        return html
    def sub(m):
        return ">" + tr(m.group(1), lang) + "<"
    return re.sub(r">([^<>]+)<", sub, html)

def missing():
    return {k: sorted(v) for k, v in _missing.items()}

if __name__ == "__main__":
    import pathlib
    D = pathlib.Path(__file__).parent
    for n in ("p1", "p2", "p3"):
        h = (D / f"{n}.html").read_text()
        h = re.sub(r"<style>.*?</style>", "", h, flags=re.S)
        for l in ("zh", "ms"):
            translate(h, l)
    m = missing()
    print(f"{len(m)} untranslated text(s)")
    for k in m:
        print(" -", k[:140])
