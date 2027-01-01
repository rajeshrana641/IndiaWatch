# Complete official lists only: every winner is in, so no company is picked or left out by us.
# key, button, unit icon, value of one icon, heading, short note, rows (name, value, detail), sources
LISTS=[
dict(k='air',b='5G airwaves',icon='w',per=1000,unit='₹ crore',h='5G airwaves auction, 2022',
 one='One signal is ₹1,000 crore. This is money the companies agreed to pay the government.',
 note='Four companies took part and all four are here. The auction raised ₹1,50,173 crore, payable over years. Three sold mobile services. Adani’s band is not for public mobile networks.',
 rows=[('Reliance Jio',88078,'five bands, all 22 zones'),('Bharti Airtel',43084,'five bands'),('Vodafone Idea',18799,'bands in selected zones'),('Adani Data Networks',212,'one band, for private networks')],
 src=[('PIB, company-wise result','https://pib.gov.in/PressReleasePage.aspx?PRID=1847279'),('Scroll, PTI','https://scroll.in/latest/1029540/5g-spectrum-auction-reliance-jio-biggest-bidder-adani-group-makes-entry-into-telecom-sector')]),
dict(k='ports',b='Airports',icon='p',per=1,unit='airports',h='Airports run as public-private partnerships',
 one='One plane is one airport.',
 note='These are the 14 airports the government listed in Parliament in December 2023, plus four added since: Navi Mumbai, Noida, Nagpur and Bhogapuram. Some came by auction, and some by buying the earlier operator. We left out Sindhudurg and Nanded, small airports the government lists separately as private, and airports that companies own themselves.',
 rows=[('Adani',8,'Mumbai, Navi Mumbai, Ahmedabad, Lucknow, Jaipur, Guwahati, Mangaluru, Thiruvananthapuram'),('GMR',5,'Delhi, Hyderabad, Goa (Mopa), Nagpur, Bhogapuram'),('Fairfax',1,'Bengaluru'),('Zurich Airport',1,'Noida (Jewar)'),('Cochin International',1,'Kochi'),('Kannur International',1,'Kannur'),('Bengal Aerotropolis',1,'Durgapur')],
 src=[('Lok Sabha reply, December 2023','https://eparlib.sansad.in/bitstream/123456789/2971684/1/AU905.pdf'),('The Secretariat, who runs which','https://thesecretariat.in/article/more-airport-privatisation-here-s-what-india-can-do-right'),('Air Cargo Week on the two new airports','https://aircargoweek.com/new-airports-signal-major-shift-in-indias-aviation-capacity-push/'),('Lok Sabha reply, February 2025','https://eparlib.sansad.in/bitstream/123456789/2988704/1/AU1432_dMaOxv.pdf'),('Sahi on Nagpur','https://www.sahi.com/news/gmr-airports-subsidiary-commences-operations-at-alluri-sitarama-raju-international-airport-3337-PE1_COR'),('ITLN on Bhogapuram','https://www.itln.in/aviation/alluri-sitarama-raju-international-airport-begins-commercial-operations-1360358')]),
dict(k='chips',b='Chip plants',icon='c',per=1000,unit='₹ crore',h='Computer chip plants approved by the Cabinet',
 one='One chip is ₹1,000 crore of planned investment.',
 note='All 12 projects approved under the first India Semiconductor Mission are here. The value is the planned size of each plant. It is not a government payment, though the mission had ₹76,000 crore set aside to support them. Partners are not shown.',
 rows=[('Tata',118646,'two plants: Dholera, Gujarat and Morigaon, Assam'),('Micron',22516,'Sanand, Gujarat'),('CG Power',7584,'Sanand, Gujarat'),('Crystal Matrix and Suchi Semicon',3936,'two plants in Gujarat, one joint figure published'),('HCL and Foxconn',3706,'Jewar, Uttar Pradesh'),('Kaynes',3307,'Sanand, Gujarat'),('SiCSem',2066,'Bhubaneswar, Odisha'),('3D Glass Solutions',1943,'Bhubaneswar, Odisha'),('ASIP',480,'Andhra Pradesh'),('CDIL',117,'Mohali, Punjab')],
 src=[('Adda247, all 12 plants','https://currentaffairs.adda247.com/semiconductor-plants-in-india-2026-complete-list-locations-and-manufacturing-details/'),('PIB, total of ₹1.64 lakh crore','https://pib.gov.in/PressReleasePage.aspx?PRID=2258116'),('ThePrint on the incentive fund','https://theprint.in/india/cabinet-approves-3-semiconductor-projects-worth-rs-1-26-lakh-cr-among-them-indias-1st-fab-unit/1984787')]),
]
_L={l['k']:l for l in LISTS}
assert sum(r[1] for r in _L['air']['rows'])==150173
assert sum(r[1] for r in _L['ports']['rows'])==18 and all(len(r[2].split(', '))==r[1] for r in _L['ports']['rows'])
assert abs(sum(r[1] for r in _L['chips']['rows'])-164000)<500
