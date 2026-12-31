"""Data for the four infographics (assets/viz.js). Every figure has a source link here."""
import csv
_r=[(x[0],list(map(float,x[1:]))) for x in csv.reader(open('tools/state_debt.csv'))]
DEBT_TOTAL=dict(_r)['All States and UTs']            # RBI Statement 19, Rs crore, end-March 2014..2026
_code=dict(zip("""Andhra Pradesh|Arunachal Pradesh|Assam|Bihar|Chhattisgarh|Goa|Gujarat|Haryana|Himachal Pradesh|Jharkhand|Karnataka|Kerala|Madhya Pradesh|Maharashtra|Manipur|Meghalaya|Mizoram|Nagaland|Odisha|Punjab|Rajasthan|Sikkim|Tamil Nadu|Telangana|Tripura|Uttar Pradesh|Uttarakhand|West Bengal""".split('|'),"AP AR AS BR CG GA GJ HR HP JH KA KL MP MH MN ML MZ NL OD PB RJ SK TN TG TR UP UK WB".split()))
# RBI Statement 20: liabilities as % of the state's economy (GSDP), end-March 2014..2026
_p="""AP 42.3,23.3,24.5,37.2,29.2,30.3,33.2,36.1,33.6,33.0,34.6,35.5,35.4
AR 32.3,34.3,30.9,28.5,31.0,33.3,40.4,46.1,48.7,51.5,55.3,55.4,59.8
AS 17.4,18.1,18.4,17.3,17.4,19.3,21.2,26.4,24.9,27.0,26.4,27.7,27.9
BR 27.9,29.0,31.4,33.0,33.5,32.0,33.3,40.1,39.8,39.4,38.7,38.0,36.8
CG 12.6,13.2,17.4,16.5,19.5,21.1,25.0,28.4,25.9,23.8,27.3,29.2,29.8
GA 37.0,29.5,28.4,26.8,26.9,28.5,30.2,35.9,36.0,32.4,30.4,29.1,25.7
GJ 23.3,22.0,22.5,20.9,20.2,20.0,20.4,22.5,20.2,19.2,18.3,17.8,17.9
HR 19.9,21.2,25.0,26.6,26.2,26.8,29.7,33.8,31.9,31.7,31.3,30.2,29.9
HP 35.7,36.8,36.1,37.6,36.8,36.6,39.1,45.4,43.1,45.2,44.8,43.6,42.8
JH 20.1,20.0,27.6,28.5,28.8,27.4,30.5,36.8,30.2,28.4,27.2,25.5,25.4
KA 17.0,17.4,17.8,17.5,18.4,19.4,21.0,25.7,25.3,24.5,25.3,25.4,26.5
KL 27.0,28.0,28.9,30.2,30.9,30.9,32.9,40.3,38.9,37.9,36.3,36.2,35.5
MP 21.9,22.7,23.6,24.0,23.8,23.5,22.8,30.7,29.5,29.9,30.1,30.8,31.3
MH 18.8,18.1,17.9,18.0,18.4,17.4,18.1,21.0,19.3,18.1,18.5,18.6,19.0
MN 43.8,40.8,41.7,41.5,37.1,38.2,38.3,43.9,43.8,42.6,40.4,40.7,39.2
ML 28.7,29.7,30.0,33.7,34.4,35.3,35.4,43.5,42.1,42.9,43.2,39.8,39.1
MZ 60.4,51.9,46.7,38.9,38.9,34.9,36.0,42.7,41.0,37.2,36.7,35.0,33.2
NL 50.3,43.2,45.7,44.0,42.6,43.9,46.6,51.1,49.1,47.6,49.3,49.4,47.0
OD 17.0,16.2,19.9,18.3,23.4,21.2,26.8,26.1,20.0,19.6,19.7,20.6,20.3
PB 30.8,31.7,34.4,42.8,41.4,41.4,42.8,47.9,45.4,46.8,46.5,46.9,46.4
RJ 23.3,24.1,30.8,33.6,33.8,34.2,35.3,40.4,38.8,37.3,37.4,37.0,35.9
SK 24.1,22.7,24.1,22.7,22.8,24.1,25.3,29.2,30.5,31.3,32.5,36.3,38.6
TN 18.5,17.3,19.4,21.8,22.3,24.6,26.5,31.8,32.2,31.7,31.0,30.2,29.2
TG 0,0,15.7,12.4,21.4,22.2,23.7,28.8,28.0,26.5,27.0,27.3,27.5
TR 34.1,34.0,28.8,30.0,30.6,30.3,33.6,40.2,36.0,32.0,28.6,29.3,30.5
UP 28.3,31.0,33.9,36.7,35.9,35.9,32.3,36.6,32.6,30.7,30.9,30.0,28.7
UK 20.3,21.1,22.7,22.8,24.1,25.8,28.2,33.4,31.0,27.6,25.9,25.3,25.3
WB 36.7,34.6,39.5,38.7,38.1,36.7,37.8,43.6,40.9,39.5,39.7,40.0,38.9"""
_p={l[:2]:list(map(float,l[3:].split(','))) for l in _p.split('\n')}
STATES=[dict(n=n,k=_code[n],d=[round(x) for x in v],p=_p[_code[n]]) for n,v in _r if n in _code]
assert len(STATES)==28 and all(len(s['p'])==len(s['d'])==13 for s in STATES)
for s in STATES:
    if s['k']=='TG': s['p'][1]=None; s['p'][0]=None

# Party income, Rs crore, ADR from audited accounts. year: (BJP income, BJP bonds, INC income, INC bonds)
MONEY={'2014-15':(970.43,0,593.31,0),'2015-16':(570.86,0,261.56,0),'2016-17':(1034.27,0,225.36,0),'2017-18':(1027.34,210.0,199.15,5.0),
'2018-19':(2410.08,1450.89,918.03,383.26),'2019-20':(3623.28,2555.0,682.21,317.86),'2020-21':(752.34,22.39,285.77,10.08),'2021-22':(1917.12,1033.70,541.28,236.10),
'2022-23':(2360.84,1294.15,452.38,171.02),'2023-24':(4340.47,1685.63,1225.12,828.36),'2024-25':(6769.15,0,918.29,0)}
# 100 income tax filers: (year, of 100 filers how many owed tax, bill per payer Rs lakh, net collection Rs lakh crore)
TAX=[('2019-20',55,1.4,4.93),('2020-21',28,2.6,4.88),('2021-22',27,3.7,6.97),('2022-23',30,3.7,8.33),('2023-24',32,4.0,10.45),('2024-25',33,4.4,12.35)]
# Exams cancelled or scrapped after a leak or rigging. (year, exam, where, lakh candidates, what happened, [(source,url)])
c='https://news.careers360.com/'
EXAMS=[
(2021,'Police Sub-Inspector','Rajasthan',3.83,'The High Court scrapped it in August 2025 over a paper leak and rigging, and the Supreme Court refused to step in on 4 May 2026. The candidates have to sit it again.',[('Lokmat Times','https://www.lokmattimes.com/national/raj-si-recruitment-exam-2021-to-be-reconducted-only-383-lakh-original-candidates-eligible/amp/'),('The Statesman','https://www.thestatesman.com/india/rajasthan-hc-upholds-single-judge-bench-verdict-cancelling-si-recruitment-exam-2021-1503577766.html')]),
(2021,'Police Sub-Inspector','Karnataka',0.54,'Rigged, not leaked: answer sheets were altered after the exam. The state cancelled the results and ordered a fresh exam.',[('Deccan Herald','https://www.deccanherald.com/india/karnataka/karnataka-govt-cancels-scam-hit-psi-recruitment-fresh-exam-soon-1104999.html'),('Free Press Journal','https://www.freepressjournal.in/education/karnataka-high-court-supports-governments-decision-psi-exam-cancelled-due-to-widespread-irregularities')]),
(2021,'Teacher Eligibility Test (UPTET)','Uttar Pradesh',20,'The paper spread on WhatsApp, and the exam was called off on the morning it was due. 23 people were arrested. It was held again in January 2022.',[('Careers360, PTI',c+'uptet-cancelled-2021-exam-after-paper-leak-23-arrested-uttar-pradesh/amp'),('Deccan Herald','https://www.deccanherald.com/india/up-tet-2021-question-paper-leaked-exam-cancelled-1055389.html')]),
(2021,'Head Clerk','Gujarat',0.88,'Police traced the leak to a printing press in Ahmedabad. The exam was cancelled.',[('Careers360, PTI',c+'guj-exam-for-recruitment-govt-posts-cancelled-after-paper-leak-key-accused-held-gujarat-head-clerk-scam/amp'),('The Wire','https://thewire.in/government/gujarats-recruitment-scam-model-11-papers-leaked-201-accused-but-no-action-taken')]),
(2022,'Police Constable','Himachal Pradesh',0.69,'Held in March and cancelled in May after a leak. Police had arrested 171 people from 10 states by June. The headcount is from the repeat exam.',[('Careers360, PTI',c+'over-69000-candidates-take-hp-police-constable-recruitment-test/amp'),('Cancellation',c+'himachal-pradesh-written-exam-recruit-police-constables-cancelled-reports-of-paper-leak-surface/amp')]),
(2022,'Civil services prelims (67th BPSC)','Bihar',6,'The paper got out just before the exam on 8 May, and it was cancelled the same day.',[('Hindustan Times','https://www.pressreader.com/india/hindustan-times-bathinda/20220509/281981791174842'),('Deccan Herald','https://www.deccanherald.com/india/bihar-bpsc-cancels-exam-after-paper-gets-leaked-1107644.html')]),
(2022,'Police Sub-Inspector','Jammu and Kashmir',0.97,'Cancelled in July 2022 over irregularities in the selection. The administration asked for a CBI inquiry.',[('Careers360, PTI',c+'jammu-and-kashmir-lg-cancels-police-si-recruitment-recommends-cbi-probe/amp')]),
(2022,'Group-I prelims (TSPSC)','Telangana',2.86,'Held in October 2022 and cancelled in March 2023, after papers were found to have leaked from inside the commission.',[('The News Minute','https://www.thenewsminute.com/telangana/telangana-hc-cancels-group-1-prelims-orders-re-exam'),('NewsMeter','https://newsmeter.in/regional/telangana/tspsc-paper-leak-group-i-aee-dao-exams-cancelled-709562')]),
(2023,'Junior Clerk','Gujarat',9.53,'Called off hours before it was due to start. The Anti-Terrorist Squad arrested 15 people that day.',[('PTI, Udayavani','https://udayavani.com/?p=1419694'),('ThePrint','https://theprint.in/india/gujarat-junior-clerk-recruitment-exam-put-off-after-question-paper-leak-ats-arrests-16-people/1341698')]),
(2023,'Assistant Engineer (TSPSC)','Telangana',0.55,'Two commission employees were among nine people arrested. The exam was cancelled.',[('The Wire','https://thewire.in/rights/telangana-exam-paper-leak-protests'),('Careers360, PTI',c+'tspsc-cancels-3-more-recruitment-tests-amid-opposition-protests-over-exam-paper-leak/amp')]),
(2023,'Police Constable','Bihar',18,'Cancelled two days after the first papers on 1 October. The later exam dates were put off too.',[('Devdiscourse','https://www.devdiscourse.com/article/law-order/2998396-bihar-police-arrests-four-in-constable-exam-paper-leak-scandal'),('News On AIR','https://newsonair.gov.in/bihar-police-constable-exam-2023-cancelled-due-to-cheating-and-paper-leaks')]),
(2024,'Graduate-level exam (JSSC-CGL)','Jharkhand',0.54,'One of the papers held on 28 January leaked and was cancelled. The headcount is for Ranchi centres that day.',[('Careers360',c+'jssc-cgl-2024-third-shift-paper-leak-former-cm-demands-cbi-investigation/amp')]),
(2024,'Review Officer (UPPSC RO/ARO)','Uttar Pradesh',10.76,'Held on 11 February and cancelled on 2 March after leak reports and protests. The headcount is of applicants.',[('The Wire','https://thewire.in/rights/uttar-pradesh-exams-cancellations-protests'),('Swarajya','https://swarajyamag.com/amp/story/uttar-pradesh%2Fdespite-yogis-earnest-push-uttar-pradeshs-government-exam-problem-is-unrelenting')]),
(2024,'Police Constable','Uttar Pradesh',48,'The biggest one here. Held on 17 and 18 February, and cancelled on 24 February.',[('The Tribune, PTI','https://www.tribuneindia.com/news/uttar-pradesh/up-government-cancels-police-constable-recruitment-exam-orders-re-examination-594134'),('The Wire','https://thewire.in/rights/uttar-pradesh-exams-cancellations-protests')]),
(2024,'Teacher recruitment (BPSC TRE-3)','Bihar',3.75,'The paper leaked before the exam on 15 March. It was held again in July.',[('Deccan Herald','https://www.deccanherald.com/amp/story/india%2Fbihar%2Fbihar-cancels-teachers-recruitment-exam-following-question-paper-leak-2945031'),('PTI, Udayavani','https://udayavani.com/english-news/bpsc-announces-fresh-dates-for-teacher-recruitment-exam-that-was-cancelled-due-to-paper-leak')]),
(2025,'Graduate-level exam (UKSSSC)','Uttarakhand',1,'Three pages got out of a centre in Haridwar on 21 September. The exam was cancelled on 11 October after protests.',[('Careers360, PTI',c+'uksssc-paper-leak-uttarakhand-government-cancels-graduate-level-examination-to-be-held-within-3-months/amp'),('Outlook','https://www.outlookindia.com/national/uttarakhand-cancels-graduate-level-exam-after-paper-leak-fresh-test-in-three-months')]),
(2026,'NEET-UG, medical entrance','All India',22,'Held on 3 May and cancelled on 12 May. The CBI is investigating. It was held again on 21 June.',[('The Tribune','https://tribuneindia.com/news/india/from-paper-leaks-to-policy-tweaks-education-sector-sees-testing-year'),('Oneindia','https://www.oneindia.com/india/neet-ug-2026-row-what-are-the-major-entrance-and-recruitment-exams-cancelled-over-paper-leaks-in-th-8085043.html')]),
(2026,'Teacher Eligibility Test (TET)','Maharashtra',4,'Cancelled the day before, after a police raid in Bhiwandi found the paper being offered for about ₹1.5 crore.',[('Ommcom News, IANS','https://ommcomnews.com/india-news/more-will-be-arrested-soon-police-on-tet-exam-paper-leak-in-maharashtra/'),('Sakshi Education','https://education.sakshi.com/en/eligibility-tests/education-news/tet-2026-exam-cancelled-after-paper-leak-check-latest-update-196248')]),
]
EX_TOTAL=round(sum(e[3] for e in EXAMS),2)
if __name__=='__main__':
    print(len(EXAMS),EX_TOTAL); b=sum(v[0] for v in MONEY.values()); i=sum(v[2] for v in MONEY.values()); print('BJP',b,'INC',i,b/i,'bonds',sum(v[1] for v in MONEY.values()),sum(v[3] for v in MONEY.values()))
    print('debt x',DEBT_TOTAL[-1]/DEBT_TOTAL[0]); up=[s['k'] for s in STATES if (s['p'][-1]-(s['p'][0] or s['p'][2]))>1]; dn=[s['k'] for s in STATES if (s['p'][-1]-(s['p'][0] or s['p'][2]))<-1]; print('up',len(up),up,'down',dn)
    print(sorted(((s['p'][-1],s['n']) for s in STATES),reverse=True)[:5],sorted((s['p'][-1],s['n']) for s in STATES)[:4])
    by={}
    for e in EXAMS: by[e[2]]=by.get(e[2],0)+e[3]
    print(sorted(by.items(),key=lambda x:-x[1]))
