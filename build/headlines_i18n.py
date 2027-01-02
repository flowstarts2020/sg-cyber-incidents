"""Chinese (zh) and Malay (ms) versions of every ticker headline in headlines.py, used by ticker.py.
Keys are the organisation names exactly as in headlines.py. Values are (Chinese, Malay).
Keep organisation names in English, and keep the same caution as the English headline
("may" = 可能 / mungkin; "under investigation" = 正在调查 / masih disiasat).
Simplified Chinese, Singapore usage: 身份证 for NRIC, 准证 for FIN, 金管局 for MAS, 网络安全局 for CSA, 个人资料保护委员会 for PDPC.
ticker.py stops with an error if an organisation has no entry here, or an entry has no organisation."""
HEADLINES_I18N = {
    'SimplyGo': (
        '10个账户遭访问，交易被拦截，无资金损失；约1万2600张全职国民服役人员优惠卡照片遭访问',
        '10 akaun diakses, transaksi disekat, tiada dana hilang; kira-kira 12,600 foto kad konsesi NSF diakses'),
    'PEM Confinement Nanny Agency': (
        '黑客窃取客户资料，可能涉及身份证号码、住址和预产期；银行资料未外泄',
        'penggodam mencuri data pelanggan; nombor NRIC, alamat dan tarikh jangka bersalin mungkin terlibat; butiran bank tidak bocor'),
    'Singapore Counselling Centre': (
        '约8,700名客户经预约平台受影响；资料被挂牌出售并遭勒索，中心未付赎金',
        'kira-kira 8,700 klien terjejas melalui platform tempahan; data ditawarkan untuk dijual dengan tuntutan tebusan, tidak dibayar'),
    'Rajah & Tann Singapore': (
        '2023年数据外泄，最多143,756人受影响；遭个人资料保护委员会罚款24万7000元',
        'sehingga 143,756 orang terjejas dalam pelanggaran 2023; didenda S$247,000 oleh PDPC'),
    'GMP Recruitment Services': (
        '勒索软件加密服务器上的个人资料；在个人资料保护委员会承诺书中披露',
        'perisian tebusan menyulitkan data peribadi dalam pelayannya; didedahkan dalam aku janji PDPC'),
    'YMCA': (
        'Youth for Causes平台遭入侵，约1万3000人受影响',
        'kira-kira 13,000 terjejas dalam pelanggaran portal Youth for Causes'),
    'Our Second Nature': (
        '销售记录系统中的顾客资料外泄；不涉及银行卡资料',
        'data pelanggan terdedah dalam sistem rekod jualan; tiada butiran kad'),
    'Agency for Integrated Care': (
        '约4,000名医护人员的资料外泄',
        'data kira-kira 4,000 kakitangan penjagaan kesihatan terdedah'),
    'Minmed Group': (
        '远程问诊和健康检查系统遭攻击；临床记录未受影响',
        'sistem telekonsultasi dan saringan kesihatan diserang; rekod klinikal tidak terjejas'),
    'Dementia Singapore': (
        'CARA SG应用用户资料可能外泄',
        'butiran pengguna aplikasi CARA SG mungkin terdedah'),
    'SPH Media': (
        '五个系统遭攻击，9%的数据库受影响',
        'lima sistem diserang, 9% pangkalan data terjejas'),
    'SATS': (
        'Tappee订餐应用在第三方供应商处遭入侵',
        'aplikasi pesanan makanan Tappee diceroboh di vendor pihak ketiga'),
    'Fullerton Health': (
        '客工医疗计划服务器中约14万条记录遭入侵',
        'kira-kira 140,000 rekod dalam pelayan pelan penjagaan pekerja asing terjejas'),
    'M1': (
        '顾客姓名、身份证资料、联系方式和地址外泄；不涉及银行卡资料',
        'nama pelanggan, butiran kad pengenalan, hubungan dan alamat bocor; tiada butiran kad bank'),
    'Doctor Anywhere': (
        '顾客个人资料外泄；临床记录未受影响',
        'data peribadi pelanggan bocor; rekod klinikal tidak terjejas'),
    'Singapore Airlines': (
        '约4万6000条订票记录经Amadeus平台外泄',
        'kira-kira 46,000 rekod tempahan terdedah melalui platform Amadeus'),
    'Moneysmart': (
        'IT系统遭入侵，新加坡和香港顾客资料受影响',
        'data pelanggan Singapura dan Hong Kong terjejas dalam pelanggaran sistem IT'),
    'KLP LLP': (
        '2024年勒索软件攻击，606,619人的资料面临风险；遭个人资料保护委员会罚款1万7500元',
        'data 606,619 orang berisiko dalam serangan perisian tebusan 2024; didenda S$17,500 oleh PDPC'),
    'Courts': (
        '2022年勒索软件攻击，约94万7000名顾客和员工的资料面临风险；遭个人资料保护委员会罚款17万8000元',
        'data kira-kira 947,000 pelanggan dan kakitangan berisiko dalam serangan perisian tebusan 2022; didenda S$178,000 oleh PDPC'),
    'DCS Card Centre': (
        '外露的信用卡系统接口被利用，约2万2000人受影响',
        'kira-kira 22,000 terjejas selepas API sistem kad yang terdedah dieksploitasi'),
    'Alliance Medinet': (
        '约11万名会员的资料可能外泄',
        'butiran kira-kira 110,000 ahli mungkin terdedah'),
    'Plaud': (
        '部分云端存储遭未经授权访问；部分顾客的录音、转录文本和AI摘要遭访问',
        'akses tanpa kebenaran ke sebahagian storan awannya; rakaman, transkrip dan ringkasan AI sesetengah pelanggan diakses'),
    'Toku': (
        '部分集团系统中的个人资料和系统凭证被复制',
        'data peribadi dan kelayakan sistem disalin daripada beberapa sistem kumpulan'),
    'Pick! Network': (
        '274条包裹和司机记录遭未经授权查阅',
        '274 rekod bungkusan dan pemandu diakses'),
    'MHC Medical Network': (
        '医疗福利应用遭未经授权访问；Income Insurance保单持有人的资料可能外泄',
        'akses tanpa kebenaran ke aplikasi faedah kesihatan; data pemegang polisi Income Insurance mungkin terdedah'),
    'Cordlife Group': (
        '一个业务应用遭未经授权访问；数据影响正在调查',
        'akses tanpa kebenaran ke satu aplikasi perniagaan; kesan data masih disiasat'),
    'Thomson Medical': (
        'IT系统遭未经授权访问，正在调查；病人护理未受影响',
        'akses tanpa kebenaran ke sistem IT masih disiasat; penjagaan pesakit tidak terjejas'),
    'Singapore Police Force': (
        '供应商配置错误导致两项电子服务外露，200多人受影响',
        'lebih 200 orang terjejas selepas salah konfigurasi vendor mendedahkan dua e-perkhidmatan'),
    'NTUC Health': (
        '乐龄护理院访客系统中约4,000份资料可能外泄',
        'kira-kira 4,000 profil mungkin terdedah dalam sistem pelawat rumah jagaan'),
    'Advancer Global': (
        '系统遭未经授权访问，约8,000人可能受影响',
        'kira-kira 8,000 individu mungkin terjejas oleh akses sistem tanpa kebenaran'),
    'Action for AIDS': (
        '勒索电邮声称客户资料被盗；说法正在调查',
        'e-mel tebusan mendakwa data klien diambil; dakwaan masih disiasat'),
    'Singapore Pools': (
        '身份验证系统遭入侵，约49万4000人受影响',
        'kira-kira 494,000 orang terjejas dalam pelanggaran sistem pengesahan identiti'),
    'Parkway Pantai (IHH)': (
        '部分医院集团网站遭未经授权访问；病人护理照常',
        'akses tanpa kebenaran ke beberapa laman web kumpulan hospital; penjagaan pesakit diteruskan'),
    'NTUC LearningHub': (
        '学员资料可能经第三方供应商被复制',
        'data pelajar mungkin disalin melalui pembekal pihak ketiga'),
    'Endowus': (
        '有人利用供应商Nightfall的权限下载客户文件；未发现客户账户遭访问',
        'fail klien dimuat turun menggunakan akses vendor Nightfall; tiada akses ke akaun klien ditemui'),
    'CTC Travel': (
        '公司WhatsApp号码发送可能含恶意文件的垃圾信息；已报警',
        'nombor WhatsApp syarikat menghantar spam dengan fail yang mungkin berniat jahat; laporan polis dibuat'),
    'Maybank Singapore': (
        '约1,160名顾客受影响；138名顾客共被未经授权转账22万7000元，已获赔偿',
        'kira-kira 1,160 pelanggan terjejas; S$227,000 dipindahkan tanpa kebenaran daripada 138 pelanggan, telah dibayar balik'),
    'Wego': (
        '酒店预订记录因系统漏洞被查看，漏洞已修复',
        'rekod tempahan hotel dilihat melalui kelemahan sistem, kini telah dibaiki'),
    'Mount Alvernia Hospital': (
        '网上服务门户中约1万2300名病人的资料可能遭访问',
        'data kira-kira 12,300 pesakit mungkin diakses dalam portal perkhidmatan dalam talian'),
    'NHG Health': (
        '客户关系管理系统遭未经授权访问，约110万人受影响',
        'kira-kira 1.1 juta orang terjejas oleh akses tanpa kebenaran ke sistem CRM'),
    'CapitaStar (CapitaLand)': (
        '会员姓名、电邮和手机号码遭访问；部分eCapitaVoucher被兑换',
        'nama, e-mel dan nombor telefon bimbit ahli diakses; sesetengah eCapitaVoucher ditebus'),
    'Aspial Lifestyle': (
        '应用用户资料被提取；顾客资料受影响程度仍在确认',
        'maklumat pengguna aplikasi diekstrak; kesan data pelanggan masih dipastikan'),
    'Rolex Singapore': (
        '顾客资料从其瑞士总部管理的系统中被导出',
        'data pelanggan dieksport daripada sistem yang dikendalikan ibu pejabatnya di Switzerland'),
    'IKEA Singapore': (
        '评论者资料经Yotpo评论平台被下载',
        'data pengulas dimuat turun melalui platform ulasan Yotpo'),
    'Seedly': (
        '前记账工具用户的个人资料和关联账户资料外泄',
        'data peribadi dan butiran akaun berpaut bekas pengguna penjejak perbelanjaan terdedah'),
    'Nium (Instarem)': (
        '网络安全事件正在调查；公司称顾客资金和个人资料未受影响',
        'insiden keselamatan siber masih disiasat; syarikat berkata tiada dana atau data peribadi pelanggan terjejas'),
    'Angra Wine & Spirit': (
        '公司WhatsApp账户被盗用来向顾客发信息，现已恢复',
        'akaun WhatsApp syarikat diambil alih dan digunakan untuk menghantar mesej kepada pelanggan, kini telah dipulihkan'),
    'Beyond The Vines': (
        '顾客联系方式和订单资料经Yotpo外泄',
        'butiran hubungan dan pesanan pelanggan terjejas melalui Yotpo'),
    'MoneyMax': (
        '部分服务器遭未经授权访问；数据影响正在调查',
        'akses tanpa kebenaran ke pelayan tertentu; kesan data masih disiasat'),
    'MyRepublic': (
        '移动用户资料及1万8450条宽带用户记录存于遭入侵的供应商系统中',
        'data pelanggan mudah alih dan 18,450 rekod pelanggan jalur lebar disimpan dalam sistem vendor yang diceroboh'),
    'Drinkies.sg': (
        '云端存储遭未经授权访问，约3万8000名顾客受影响',
        'kira-kira 38,000 pelanggan terjejas oleh akses storan awan tanpa kebenaran'),
    'Robinsons': (
        '顾客联系方式和订单资料经Yotpo被下载',
        'butiran hubungan dan pesanan pelanggan dimuat turun melalui Yotpo'),
    'Chan Brothers': (
        '第三方服务器遭入侵，约8万名顾客受影响，包括护照资料',
        'kira-kira 80,000 pelanggan terjejas, termasuk butiran pasport, melalui pelayan pihak ketiga'),
    'Swee Lee': (
        '顾客联系方式经服务供应商被下载',
        'butiran hubungan pelanggan dimuat turun melalui pembekal perkhidmatan'),
    'Koufu (EAT app)': (
        'Eat应用数据的存档备份在前IT供应商处遭访问',
        'sandaran arkib data aplikasi Eat diakses di bekas vendor IT'),
    'Parking.sg': (
        '第三方登录服务配置错误，4万7800多条停车记录遭访问',
        'lebih 47,800 rekod letak kereta diakses melalui perkhidmatan log masuk pihak ketiga yang salah konfigurasi'),
    'Sgcarmart / MyCarForum': (
        '共用的会员记录可能遭访问；密码已重置',
        'rekod keahlian yang dikongsi mungkin diakses; kata laluan ditetapkan semula'),
    'James Cook University': (
        '新加坡学生的联系方式和身份资料外泄',
        'butiran hubungan dan pengenalan pelajar Singapura terdedah'),
    'Changi Airport Group': (
        '170万名旅客的资料被盗，包括护照资料',
        'data 1.7 juta penumpang diambil, termasuk maklumat pasport'),
    'Atlas Kitchen': (
        '74个商家账户中34万名食客的订单记录遭入侵',
        'rekod pesanan 340,000 pelanggan restoran terjejas merentasi 74 akaun peniaga'),
    'iChange (Intraco)': (
        '服务器遭未经授权访问，网上服务中断；数据影响正在调查',
        'akses pelayan tanpa kebenaran mengganggu perkhidmatan dalam talian; kesan data masih disiasat'),
    'Secura Group': (
        '前监票人遭入侵后，1,506名股东的资料被公开',
        'butiran 1,506 pemegang saham disiarkan selepas pelanggaran di bekas pemeriksa undi'),
    'The Assembly Place': (
        '旗下Campus学生宿舍网站遭未经授权访问',
        'akses tanpa kebenaran ke laman web asrama pelajar Campus miliknya'),
    'Zero1': (
        '用户姓名、身份证号码、联系方式和地址遭入侵',
        'nama, NRIC, butiran hubungan dan alamat pelanggan terjejas'),
    'UOB-Kay Hian': (
        '约9万5000名客户受影响；未发现未经授权交易',
        'kira-kira 95,000 klien terjejas; tiada transaksi tanpa kebenaran ditemui'),
    'Azalea Investment Mgmt': (
        '约8万7000名投资者和债券持有人受影响',
        'kira-kira 87,000 pelabur dan pemegang bon terjejas'),
}
