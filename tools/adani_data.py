"""Adani tab data. Only awards by a government body with a published rupee value and a source are counted.
A = (year, state id, project, value in ₹ crore, awarding side, was the state's government BJP-led or a BJP ally at the award?, note, [(source,url)])
state 'in' = all India."""
BS='https://www.business-standard.com/'
A=[
(2015,'kl','Vizhinjam seaport',7525,'State','other','Congress-led government. About ₹2,454 crore of this was Adani’s share, by one 2015 report; the state paid for much of the rest.',[('Business Standard',BS+'article/news-ians/kerala-inks-agreement-with-adanis-for-vizhinjam-port-115081701054_1.html'),('The News Minute','https://www.thenewsminute.com/amp/story/kerala/more-two-decades-after-it-was-conceived-keralas-vizhinjam-port-project-become-reality-30495')]),
(2018,'ct','Bilaspur–Pathrapali highway',1140,'Centre','bjp','',[('Adani Enterprises accounts','https://connect.adani.com/annual_report/2025/ael/pdf/consolidated-financials.pdf')]),
(2019,'tg','Suryapet–Khammam highway',1566,'Centre','other','',[('Adani Enterprises accounts','https://connect.adani.com/annual_report/2025/ael/pdf/consolidated-financials.pdf')]),
(2019,'mh','Kharghar–Vikhroli power line, Mumbai',1890,'State','other','Awarded in December 2019 under the Shiv Sena, NCP and Congress government.',[('T&D India','https://www.tndindia.com/kharghar-vikhroli-line-targeted-to-commission-by-december-2022/')]),
(2020,'ap','Vijayawada bypass',1546,'Centre','other','',[('Business Standard',BS+'amp/article/news-cm/adani-enterprises-inches-higher-after-order-win-120031100522_1.html')]),
(2020,'in','8 GW solar power with panel factories (SECI)',45000,'Centre','in','Spread over several states, so it is not placed in any one.',[('The Tribune','https://www.tribuneindia.com/news/business/adani-bags-rs-45-000-crore-solar-project-from-seci-97181/amp'),('Deccan Herald','https://www.deccanherald.com/business/adani-green-bags-rs-45000-cr-solar-project-from-seci-847439.html')]),
(2021,'kl','Azhiyur–Vengalam highway',1838,'Centre','other','',[('Business Standard',BS+'article/news-cm/adani-enterprises-bags-loa-for-road-project-from-nhai-121011400529_1.html')]),
(2021,'tg','Kodad–Khammam highway',1040,'Centre','other','',[('PSU Connect','https://www.psuconnect.in/corporate-news/adani-transport-ltd-won-a-highway-project-from-nhai-worth-rs-1-039-crore')]),
(2021,'or','Badakumari–Karki highway',1169,'Centre','other','',[('The Tribune','https://www.tribuneindia.com/news/business/adani-enterprises-bags-rs-1-169-crore-highway-project-from-nhai-in-odisha-233693/amp')]),
(2021,'up','Ganga Expressway, three sections',17085,'State','bjp','',[('Business Standard',BS+'article/news-cm/adani-enterprises-advances-on-securing-order-from-upeida-121122100435_1.html')]),
(2022,'mh','Kagal–Satara highway',2008,'Centre','other','Awarded in early 2022, before the state government changed that June.',[('Adani Enterprises results','https://www.adanienterprises.com/-/media/project/enterprisesv1/investors/investor-downloads/results-presentations/ael-performance-highlights-q4-22.pdf')]),
(2022,'mh','Dharavi redevelopment, Mumbai',5069,'State','bjp','This is Adani’s winning bid. The full cost will be far higher. The Supreme Court upheld the award in December 2026.',[('Business Standard',BS+'article/companies/adani-properties-bags-rs-5-069-crore-dharavi-redevelopment-project-122112900969_1.html'),('Bloomberg','https://www.bloomberg.com/news/articles/2026-12-04/india-top-court-upholds-adani-contract-for-dharavi-slum-revamp')]),
(2022,'mh','Smart meters, BEST Mumbai',1300,'State','bjp','',[('Adani Energy Solutions','https://www.adanienergysolutions.com/-/media/project/transmission/investor/documents/equity-presentations/aesl-equity-investor-presentation-february-2025.pdf')]),
(2023,'as','Smart meters',840,'State','bjp','',[('Adani Energy Solutions','https://www.adanienergysolutions.com/-/media/project/transmission/investor/documents/equity-presentations/aesl-equity-investor-presentation-february-2025.pdf')]),
(2023,'ap','Smart meters, three utilities',5170,'State','other','YSR Congress government.',[('Adani Energy Solutions','https://www.adanienergysolutions.com/-/media/project/transmission/investor/documents/equity-presentations/aesl-equity-investor-presentation-february-2025.pdf')]),
(2023,'mh','Smart meters, two zones',13888,'State','bjp','',[('ThePrint / PTI','https://theprint.in/economy/adani-group-bags-rs-13888-crore-worth-contracts-for-smart-meter-installation-in-maharashtra/1772436/')]),
(2023,'br','Smart meters, north Bihar',3100,'State','other','Awarded in August 2023, when JD(U) governed with the RJD and Congress.',[('Adani Energy Solutions','https://www.adanienergysolutions.com/-/media/project/transmission/investor/documents/equity-presentations/aesl-equity-investor-presentation-february-2025.pdf')]),
(2023,'ut','Smart meters',810,'State','bjp','',[('Adani Energy Solutions','https://www.adanienergysolutions.com/-/media/project/transmission/investor/documents/equity-presentations/aesl-equity-investor-presentation-february-2025.pdf')]),
(2024,'gj','Khavda power lines, Phase IV-D',3455,'Centre','bjp','',[('ThePrint / PTI','https://theprint.in/economy/adani-energy-solutions-net-profit-jumps-80-pc-to-rs-625-cr-in-q3/2459006/')]),
(2024,'rj','Bhadla–Fatehpur power corridor',25000,'Centre','bjp','Runs from Rajasthan into Uttar Pradesh. Counted once, in Rajasthan.',[('ThePrint / PTI','https://theprint.in/economy/adani-energy-solutions-net-profit-jumps-80-pc-to-rs-625-cr-in-q3/2459006/')]),
(2025,'mh','Motilal Nagar redevelopment, Mumbai',36000,'State','bjp','',[('Free Press Journal','https://www.freepressjournal.in/amp/mumbai/mumbai-news-adani-group-wins-36000-crore-motilal-nagar-redevelopment-project-mhada-retains-control'),('The Wire','https://m.thewire.in/government/after-controversial-dharavi-redevelopment-plan-adani-enters-agreement-to-redevelop-motilal-nagar')]),
(2025,'up','1,500 MW coal power supply',17000,'State','bjp','Announced as about $2 billion. Our conversion at ₹85 to the dollar.',[('Power Line','https://powerline.net.in/2025/05/12/adani-power-secures-loa-to-supply-1500-mw-to-uttar-pradesh/')]),
(2025,'br','2,400 MW Pirpainti coal power plant',26100,'State','bjp','Announced as about $3 billion. Our conversion at ₹87 to the dollar. JD(U) and BJP government.',[('The Tribune','https://www.tribuneindia.com/news/business/adani-power-receives-loa-for-2400-mw-greenfield-thermal-power-plant-in-bihar/amp')]),
(2025,'mp','800 MW Anuppur coal power plant',10500,'State','bjp','A further 800 MW was added in September 2025. We found no separate published cost, so it is not counted.',[('Outlook Business','https://www.outlookbusiness.com/amp/story/corporate/adani-power-bags-loa-to-supply-power-from-800-mw-thermal-plant-in-mp'),('Adani','https://connect.adani.com/media/2025/aug25/power4')]),
(2025,'ut','Sonprayag–Kedarnath ropeway',4081,'Centre','bjp','',[('The Statesman','https://www.thestatesman.com/tag/kedarnath-ropeway-project')]),
(2025,'as','3,200 MW coal power plant',48000,'State','bjp','',[('The Statesman','https://www.thestatesman.com/business/adani-to-invest-rs-63000-crore-in-power-generation-projects-in-assam-1503512223.html/amp')]),
(2025,'as','Two pumped storage plants, 2,700 MW',15000,'State','bjp','',[('Adani','https://www.adani.com/newsroom/media-releases/adani-to-invest-rs-63000-cr-in-transformative-energy-projects-in-assam')]),
(2025,'gj','Khavda–South Olpad power corridor',16468,'Centre','bjp','',[('Central regulator’s order','https://www.adanienergysolutions.com/-/media/project/transmission/regulatory-tabs/tariff-orders/tariff-orders/kps-iii-hvdc-transmission-limited.pdf')]),
(2026,'ap','Vizag power lines',8500,'Centre','bjp','TDP-led government that includes the BJP.',[('Business Today','https://www.businesstoday.in/markets/stocks/story/adani-energy-wins-rs-8500-crore-andhra-pradesh-order-stock-reacts-545068-2026-07-24')]),
(2026,'mh','Satara power lines',4700,'Competitive bid','bjp','',[('FACT','https://www.fact.net.in/business/adani-energy-wins-rs-4700-crore-maharashtra-transmission-project')]),
]
# Forbes India Rich List, US$ billion, published each autumn
WEALTH={2014:7.1,2015:7.0,2016:6.3,2017:11,2018:11.9,2019:15.7,2020:25.2,2021:74.8,2022:150,2023:68,2024:116,2025:92,2026:112.7}
Y=range(2014,2027)
def yrs(*r):
    o=set()
    for a in r: o|=set(range(a[0],a[1]+1)) if isinstance(a,tuple) else {a}
    return o
# BJP, or an alliance including the BJP, in the state government on 31 December
B=dict(gj=yrs((2014,2026)),ga=yrs((2014,2026)),hr=yrs((2014,2026)),mp=yrs((2014,2017),(2020,2026)),ct=yrs((2014,2017),(2023,2026)),rj=yrs((2014,2017),(2023,2026)),
 mh=yrs((2014,2018),(2022,2026)),pb=yrs((2014,2016)),jh=yrs((2014,2018)),jk=yrs((2015,2017)),ut=yrs((2017,2026)),up=yrs((2017,2026)),hp=yrs((2017,2021)),dl=yrs((2025,2026)),
 br=yrs((2017,2021),(2024,2026)),wb=yrs(2026),**{'or':yrs((2024,2026)),'as':yrs((2016,2026))},ap=yrs((2014,2017),(2024,2026)),ka=yrs((2019,2022)),ar=yrs((2016,2026)),mn=yrs((2017,2024),2026),
 tr=yrs((2018,2026)),ml=yrs((2018,2026)),nl=yrs((2014,2026)),sk=yrs((2019,2026)),py=yrs((2021,2026)))
C=dict(jk=yrs((2018,2023)),dl=yrs(2014),mn=yrs(2025))   # central rule
