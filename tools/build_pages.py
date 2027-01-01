"""Builds the topic pages from the tables in index.html, so the homepage stays the single source.
Run from the repo root after editing index.html:  python3 tools/build_pages.py <facts checked to> <published>
e.g. python3 tools/build_pages.py 2026-12-31 2027-01-01"""
import sys, json, re, html, datetime, pathlib
from bs4 import BeautifulSoup
DATE=sys.argv[1]  # the facts are checked up to this date
PUB=sys.argv[2] if len(sys.argv)>2 else DATE  # the day the pages were last edited
D=datetime.date.fromisoformat(DATE); NICE=f"{D.day} {D:%B %Y}"; BASE='https://indiawatch.net'
_p=datetime.date.fromisoformat(PUB); PNICE=f"{_p.day} {_p:%B %Y}"
home=BeautifulSoup(open('index.html',encoding='utf8').read(),'html.parser')
def table(anchor):
    out=[]
    for tr in home.find(id=anchor).find_next('table').tbody.find_all('tr'):
        out.append(tr.find_all('td'))
    return out
inner=lambda t:t.decode_contents().strip()
text=lambda t:re.sub(r'\s+',' ',t.get_text(' ',strip=True))
def split(td):
    """(heading, small lines, body html, sources html)"""
    td=BeautifulSoup(str(td),'html.parser').td
    h=td.select_one('.cw-h'); mut=[text(m) for m in td.select('.cw-mut')]; s=td.select_one('.cw-src')
    src=inner(s) if s else ''
    ht=text(h) if h else ''
    for x in td.select('.cw-h,.cw-mut,.cw-src'): x.decompose()
    return ht,mut,inner(td),src
slug=lambda t:re.sub(r'[^a-z0-9]+','-',t.lower()).strip('-')[:60]
srcs=lambda s:f'<p class="src">Sources: {s}</p>' if s else ''
L=lambda u,t:f'<a href="{u}" rel="noopener">{t}</a>'

cases=''.join((lambda h,m,b,s,d,st:f'<section id="{slug(h)}"><h2>{h}</h2><p class="meta">{d} · {st}</p><p>{b}</p>{srcs(s)}</section>')(*split(r[1]),text(r[0]),text(r[2])) for r in table('latest-cases'))
assert 'in the RTI section below' in cases
cases=cases.replace('in the RTI section below','on the <a href="/rti-activists-killed/">RTI activists page</a>')
people=''.join((lambda h,m,b,s,c,st:f'<section id="{slug(h)}"><h2>{h}</h2><p class="meta">{" · ".join(m)} · {c}</p><p><b>{st}.</b> {b}</p>{srcs(s)}</section>')(*split(r[0])[:2],*split(r[2])[2:],text(r[1]),text(r[3])) for r in table('case-status'))
RT=table('rti-activists'); rti='' ; names=[]
for r in RT:
    h,m,_,_=split(r[0]); _,_,b,s=split(r[2]); names.append((h,m))
    rti+=f'<section id="{slug(h)}"><h2>{h}</h2><p class="meta">{" · ".join(m)}</p><p><b>Known for:</b> {inner(r[1])}</p><p><b>What happened:</b> {b}</p><p><b>Linked to RTI work?</b> {inner(r[3])}</p>{srcs(s)}</section>'
N=len(RT)
OUT='https://www.outlookindia.com/national/bengaluru-rti-activist-naveen-kumar-murder-bidar-delhi-killings-whistleblower-protection'
quick='<table><thead><tr><th>Name</th><th>Where</th><th>When</th></tr></thead><tbody>'+''.join(f'<tr><td><a href="#{slug(h)}">{h}</a></td><td>{m[0]}</td><td>{m[1]}</td></tr>' for h,m in names)+'</tbody></table>'

P=[
dict(slug='rti-activists-killed',crumb='RTI activists killed',
 title='RTI Activists Killed in India: 2025–2026 List and Case Status',
 desc=f'{N} RTI activists killed in India from March 2025 to December 2026: who they were, what they had asked about, arrests so far, and whether police link the killing to RTI work.',
 h1='RTI activists killed in India, 2025 to 2026',
 lead=f'We list {N} people who used the Right to Information Act and were killed between March 2025 and December 2026. Three of them died in December 2026 alone. In several cases police say the motive was a family, property or political dispute, so each entry says whether a link to RTI work is claimed.',
 body=f'<h2>The list at a glance</h2>{quick}{rti}',
 faq=[('How many RTI activists have been killed in India?',f'A Commonwealth Human Rights Initiative tracker cited in October 2025 lists 108 RTI users killed since 2005. There is no official count. ({L(OUT,"Outlook")})'),
  ('Is there a law to protect RTI activists?',f'The Whistle Blowers Protection Act got the President’s assent on 9 May 2014 but has not been brought into force. In December 2025 the government said it still needed amendments. ({L(OUT,"Outlook")})'),
  ('Why does the list start in March 2025?','We searched from January 2024 but found no 2024 killing with enough reliable detail to include. The list may be incomplete.')]),
dict(slug='corruption-cases',crumb='Latest corruption cases',
 title=f'Corruption Cases in India {D:%Y}: Latest CBI, ED and CAG Cases',
 desc='The latest corruption cases in India: ED officers arrested by the CBI, the IRCTC hotels trial, the Haryana bank deposit scam, bribery arrests and audit findings, with sources.',
 h1=f'Latest corruption cases in India, {D:%B %Y}',
 lead='The newest cases first, with where each one stands and links to the reports. An arrest or a charge is not a conviction.',
 body=cases,
 faq=[('Where does India rank on corruption?',f'India ranked 91st of 182 countries in the Corruption Perceptions Index 2025, with a score of 39 out of 100. It was 96th a year earlier. The index measures perception, not proven cases. ({L("https://www.newsbytesapp.com/news/india/corruption-perceptions-index-2025-india-ranks-91st-among-182-countries/story","NewsBytes")})'),
  ('Does the CBI need permission to investigate officials?',f'Section 17A of the Prevention of Corruption Act requires government approval to probe an official’s decisions. Two Supreme Court judges split on whether it is valid in January 2026, so a larger bench will decide. In October 2026 the court said it does not protect someone accused of asking for a bribe. ({L("https://www.newsonair.gov.in/sc-delivers-split-verdict-on-validity-of-section-17a-of-prevention-of-corruption-act-mandates-prior-sanction-before-initiating-inquiry","News On AIR")} · {L("https://www.deccanherald.com/india/no-blanket-protection-under-section-17a-for-demanding-bribes-supreme-court-4188882","Deccan Herald")})')]),
dict(slug='politicians-corruption-cases',crumb='Politicians: case status',
 title='Indian Politicians’ Corruption Cases: Current Status, 2026',
 desc='Where corruption cases against Indian politicians stand: Arvind Kejriwal, Tejashwi Yadav, Lalu Prasad, Sonia and Rahul Gandhi, Hemant Soren and others, with sources.',
 h1='Corruption cases against Indian politicians: where each one stands',
 lead='Politicians from several parties, and one former judge. We list only cases whose status we could check, and give the other side where it was reported. A charge is not a conviction.',
 body=people,
 faq=[('Is Arvind Kejriwal still on trial in the liquor policy case?','No. A Delhi court discharged him, Manish Sisodia and 21 others in the CBI case on 27 February 2026. The CBI’s appeal is pending in the Delhi High Court.')]),
dict(slug='gyanesh-kumar-supreme-court-case',crumb='CEC Gyanesh Kumar case',
 title='CEC Gyanesh Kumar: Supreme Court Cases and Timeline, 2026',
 desc='What the Supreme Court is hearing about Chief Election Commissioner Gyanesh Kumar: the challenge to his appointment, the claim he acted alone, and what the ECI says.',
 h1='Gyanesh Kumar in the Supreme Court: what is being decided',
 lead='The Supreme Court has asked the Centre and the Election Commission to answer a challenge to the appointments of Chief Election Commissioner Gyanesh Kumar and two Commissioners. No court has ruled that he acted unlawfully.',
 body=f'''<section><h2>Timeline</h2><ul>
<li><b>15 March 2024:</b> Kumar becomes an Election Commissioner under the 2023 appointment law.</li>
<li><b>19 February 2025:</b> he becomes Chief Election Commissioner.</li>
<li><b>September 2026:</b> The Indian Express reports that Commissioners Sukhbir Singh Sandhu and Vivek Joshi objected at least 14 times to orders on voter rolls.</li>
<li><b>5 October 2026:</b> the Supreme Court issues notice on a plea saying he took decisions alone, but passes no interim order. ({L("https://lawbeat.in/amp/top-stories/supreme-court-issues-notice-on-plea-against-chief-election-commissioner-gyanesh-kumar-no-interim-orders-on-eci-decision-making-1638397","LawBeat")})</li>
<li><b>7 December 2026:</b> the court issues notice on a separate challenge to the appointments of all three, to be heard with the other cases. ({L("https://lawtrend.in/supreme-court-notice-cec-election-commissioners-appointments/","Law Trend")} · {L("https://www.millenniumpost.in/big-stories/sc-issues-notice-to-centre-ec-on-plea-challenging-appointments-of-gyanesh-kumar-two-others-685977","Millennium Post")})</li></ul></section>
<section><h2>What the Election Commission says</h2><p>The ECI says differing views are a normal part of its work and that all its final decisions were unanimous.</p></section>
<p>{L("/#ec","Read the full profile, the law and both sides on IndiaWatch")}</p>''',
 faq=[('Has Gyanesh Kumar been removed or suspended?','No. As of 31 December 2026 the Supreme Court has issued notices but has not suspended or removed him.')]),
]
import sys as _s; _s.path.insert(0,'tools')
from whistleblowers import W
died=[w for w in W if w[2]=='died']; hurt=[w for w in W if w[2]=='hurt']
tab=lambda L_:'<table><thead><tr><th>Name</th><th>What happened</th></tr></thead><tbody>'+''.join(f'<tr><td><a href="#{slug(w[0])}">{w[0]}</a></td><td>{w[3]}</td></tr>' for w in L_)+'</tbody></table>'
ent=lambda L_:''.join(f'<section id="{slug(n)}"><h2>{n}</h2><p class="meta">{m}</p><p><b>Exposed:</b> {e}</p><p><b>What happened:</b> {h}</p><p><b>Where it stands:</b> {s}</p>'+(f'<p><b>Also on record:</b> {o}</p>' if o else '')+srcs(' · '.join(L(u,t) for t,u in S))+'</section>' for n,m,g,k,e,h,s,o,S in L_)
WORDS={5:'Five',6:'Six',7:'Seven',8:'Eight',9:'Nine',10:'Ten'}
P.insert(1,dict(slug='whistleblowers-india',crumb='Whistleblowers: what happened next',
 title='Whistleblowers in India Killed, Suspended or Arrested: The Cases',
 desc=f'{len(W)} people who reported alleged corruption in India, and what happened to them: killed, shot, suspended, transferred, arrested or sacked. Case status and sources for each.',
 h1='Whistleblowers in India: what happened after they reported wrongdoing',
 lead=f'{len(W)} officers, journalists and activists who reported alleged wrongdoing, and what followed. {WORDS[len(died)]} died. {WORDS[len(hurt)]} were shot, arrested, suspended, transferred or dismissed. One thing following another does not prove it was punishment, so each entry gives the official reason or the other side where one was reported.',
 body=f"""<h2>Those who died</h2>{tab(died)}<h2>Those who paid in other ways</h2>{tab(hurt)}
<section><h2>What the cases show</h2><ul><li><b>Two of the {WORDS[len(died)].lower()} deaths led to convictions that we could confirm.</b> One ended in acquittals, one is before a court, one was ruled an accident, and we found no outcome for one.</li><li><b>Cases against the person who spoke up often fell away.</b> Pawan Jaiswal was cleared by police, Ashok Khemka’s charge sheet was dropped, and the Supreme Court quashed charges against Dr Anand Rai.</li><li><b>It is not one party or one state.</b> The cases come from nine states and Jammu and Kashmir, under governments of different parties.</li></ul></section>
{ent(died)}{ent(hurt)}
<section><h2>RTI activists killed since 2025</h2><p>We track {N} more people on a separate page: <a href="/rti-activists-killed/">RTI activists killed in India, 2025 to 2026</a>.</p></section>""",
 faq=[('Does India have a law to protect whistleblowers?',f'There is a law, but it is not in force. The Whistle Blowers Protection Act got the President’s assent on 9 May 2014. In December 2025 the government said it still needed amendments. ({L(OUT,"Outlook")})'),
  ('How were these cases chosen?','Each has at least two published sources, and the person had raised a specific complaint about corruption or misuse of public resources. Many more cases exist. We left out those we could find in only one report.')]))
# ---------- Adani: shared by the homepage tab and /adani-contracts/ ----------
from adani_data import A as AW,B as RUL,C as CEN
def cr(v):
    if v>=1e5: return f'₹{v/1e5:.2f} lakh crore'
    s=str(v); return '₹'+(s if len(s)<4 else (s[:-5]+',' if len(s)>5 else '')+s[-5:-3]+','+s[-3:])+' crore'
MAP=json.load(open('tools/india_map.json')); SN=lambda i:'Several states' if i=='in' else MAP[i]['n']
TOT=sum(a[3] for a in AW); G={g:sum(a[3] for a in AW if a[5]==g) for g in('bjp','other','in')}; pc=lambda v:round(v/TOT*100)
used=set(a[1] for a in AW)
js=open('tools/adani_component.js',encoding='utf8').read().replace('__DATA__',json.dumps(dict(a=AW,b={k:sorted(v) for k,v in RUL.items()},c={k:sorted(v) for k,v in CEN.items()}),ensure_ascii=False,separators=(',',':'))).replace('__MAP__',json.dumps(MAP,separators=(',',':')))
pathlib.Path('assets').mkdir(exist_ok=True); open('assets/adani.js','w',encoding='utf8').write(js)
import hashlib; AV=hashlib.md5(js.encode()).hexdigest()[:8]
X=lambda u,t:f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
LAND=[('Projects Adani says are not its own (Great Nicobar, Vadhvan port)',42500),('Government-owned mines it runs under contract',37000),('Projects still being planned',32000),('Coal and mineral blocks won at auction',24000),('Came with companies it bought',7000),('Pirpainti power plant, Bihar',1250)]
land=''.join(f'<li><span>{n}</span><b>{v:,}</b><i style="width:{v/425:.0f}%"></i></li>'.replace(f'{v:,}',f'{v:,} acres') for n,v in LAND)
CENT=sum(a[3] for a in AW if a[4]=='Centre'); STT=sum(a[3] for a in AW if a[4]=='State'); OTH=TOT-CENT-STT
NOTE=f'<p class="ad-note"><b>Read this first.</b> The values are published project costs, contract values or winning bids, added together. They are not government payments or company profits. An award is not evidence of wrongdoing.</p>'
ADANI=f"""{NOTE}<div id="adani-viz" data-v="{AV}"><noscript>The animated map needs JavaScript. Every figure is in the tables on the <a href="/adani-contracts/">full page</a>.</noscript></div>
<div class="ad-txt">
<h2>What this counts, and what it leaves out</h2>
<ul><li><b>Counted:</b> {len(AW)} projects a government body awarded to an Adani company since 2014, where a rupee value was published. They add up to <b>{cr(TOT)}</b>.</li>
<li><b>The value is the size of the project</b>, such as its cost, contract value or winning bid. It is not cash paid to Adani. In most cases Adani invests the money and earns it back from users or the state over decades.</li>
<li><b>Who made the awards.</b> Central government bodies: {cr(CENT)}. State bodies: {cr(STT)}. One tender worth {cr(OTH)} is listed without a clear awarding side. The full table shows this for each project.</li>
<li><b>The mix matters.</b> A project cost, a contract value and a winning bid measure different things. We list them together because most reports give only one of them. Where a project has other owners, the full value is counted, not Adani’s share.</li>
<li><b>The true total is higher.</b> No public list of all Adani contracts exists. We left out awards with no published value, including the six airports won in 2019, a 6,600 MW power deal in Maharashtra in 2024, and mining contracts. Companies Adani bought privately are also left out.</li>
<li><b>Read the party split with care.</b> {pc(G['bjp'])}% of the value came where the BJP or an ally governed the state, {pc(G['other'])}% where other parties did, and {pc(G['in'])}% was one solar award spread over several states. The BJP and its allies also govern most large states, and central agencies made many of these awards. The split does not prove favouritism.</li></ul>
<h2>Coal power deals since 2024</h2>
<p>The Reporters’ Collective looked at 12 long-term coal power tenders from March 2024 to January 2026. Adani won in all eight run by BJP-governed states, alone or with others, and in one of the four run by opposition states. It estimates the contracts could bring Adani more than ₹13.27 lakh crore in revenue over 25 years. That is future revenue, a different measure, so it is not added to the total above.</p>
<p><b>Adani’s reply:</b> it says it won through competitive bidding with tariffs approved by regulators, that politics has no bearing on its bids, and that it has also won in states the BJP does not govern.</p>
<p class="ad-src">Sources: {X('https://www.reporters-collective.in/trc/adani-group-sweeps-all-coal-power-tenders-from-bjp-states','The Reporters’ Collective')} · {X('https://www.orissapost.com/adani-secures-all-coal-power-contracts-awarded-by-bjp-ruled-states-since-2024-report/','OrissaPOST')}</p>
<h2>Rahul Gandhi’s land claim in Parliament: not verified</h2>
<p>On 28 December 2026 he told the Lok Sabha that 1.5 lakh acres of tribal land had been given to Adani. The Congress then circulated a list of 44 projects covering 1,46,690 acres. The government asked for proof, and on 30 December Adani rejected the claim. Its own breakdown of the list:</p>
<ul class="ad-land">{land}</ul>
<p>These rounded figures come to about 1.44 lakh acres, a little short of the list. The two sides are partly arguing about different things: the Congress list adds up project areas, while Adani says area is not ownership. We have not been able to check either side’s figures against land records, so no land figure is in our totals.</p>
<p class="ad-src">Sources: {X('https://m.thewire.in/article/politics/why-are-you-saving-adani-rahul-gandhi-says-in-lok-sabha-accusing-bjp-of-handing-over-tribal-land','The Wire')} · {X('https://www.oneindia.com/india/adani-and-tribal-land-row-rahul-gandhis-claims-challenged-by-bjp-mp-nishikant-dubey-what-do-the-r-8303537.html','Oneindia')} · {X('https://www.aninews.in/news/business/adani-group-rejects-congress-allegation-of-being-gifted-15-lakh-acres-of-adivasi-land-issues-project-wise-clarification20261230211817/','ANI on Adani’s reply')} · {X('https://tfipost.com/2026/12/adani-group-delivers-point-by-point-rebuttal-to-rahul-gandhis-1-5-lakh-acre-allegation-exposes-congresss-misrepresentation-of-facts/','TFI Post, breakdown')}</p>
<h2>The 2019 airport auction</h2>
<p>Adani won all six airports offered in 2019 (Ahmedabad, Lucknow, Jaipur, Mangaluru, Guwahati and Thiruvananthapuram) without having run one before. The Indian Express reported that the finance ministry’s economic affairs department wanted a limit of two airports per bidder and that NITI Aayog raised concerns about inexperienced bidders. Neither view prevailed. The government and Adani say the bidding was open and that Adani offered the most per passenger.</p>
</div>"""
import houses_data as HD
hjs=open('tools/houses.js',encoding='utf8').read().replace('__DATA__',json.dumps(HD.LISTS,ensure_ascii=False,separators=(',',':')))
open('assets/houses.js','w',encoding='utf8').write(hjs); HV=hashlib.md5(hjs.encode()).hexdigest()[:8]
HN=len({r[0] for l in HD.LISTS for r in l['rows']}); HW=lambda l,v:f"{v:,}" if l['per']==1 else cr(v)
HTAB=''.join(f'<section id="{l["k"]}"><h2>{l["h"]}</h2><div class="viz-tb"><table><thead><tr><th>Company</th><th>{"Airports" if l["per"]==1 else "Amount"}</th><th>Details</th></tr></thead><tbody>'+''.join(f'<tr><td><b>{r[0]}</b></td><td>{HW(l,r[1])}</td><td>{r[2]}</td></tr>' for r in l['rows'])+f'</tbody></table></div><p>{l["note"]}</p><p class="ad-src">Sources: '+' · '.join(X(u,t) for t,u in l['src'])+'</p></section>' for l in HD.LISTS)
HVIZ='<div id="hs-viz" style="min-height:420px"><noscript>The picture needs JavaScript. The figures are on the <a href="/big-companies-india/">full page</a>.</noscript></div>'
ADCSS=""".viz-tb{overflow-x:auto}.ad-note{margin:10px 20px 0;max-width:820px;padding:12px 16px;border-left:4px solid var(--accent,#95483f);background:var(--card-bg,#fff);font:16px/1.5 'Source Sans 3',system-ui,sans-serif}main .ad-note{margin:0 0 14px}#pane-adani .ad-txt,#pane-adani #adani-viz{padding:16px 20px}#adani-viz:not([data-on]){min-height:760px}.ad-txt{max-width:820px;font:17px/1.6 'Source Serif 4',Georgia,serif}.ad-txt h2{font:700 21px/1.3 Lora,Georgia,serif;margin:28px 0 8px}.ad-txt p{margin:0 0 10px}.ad-txt ul{margin:0 0 10px;padding-left:20px}.ad-txt li{margin:0 0 8px}.ad-txt a{color:var(--accent,#8a3a31)}.ad-src{font:15px/1.6 'Source Sans 3',system-ui,sans-serif;opacity:.85}
.ad-txt .ad-land{list-style:none;padding:0;font:16px/1.4 'Source Sans 3',system-ui,sans-serif}.ad-land li{display:grid;grid-template-columns:1fr auto;gap:2px 12px;margin:0 0 12px}.ad-land i{grid-column:1/-1;height:10px;background:var(--accent,#95483f);border-radius:0 4px 4px 0}"""
idx=open('index.html',encoding='utf8',newline='').read(); a0,a1='<!--ADANI:START-->','<!--ADANI:END-->'
assert idx.count(a0)==idx.count(a1)==1
HHOME='<div style="padding:18px 20px 0"><h2 style="font:700 26px/1.25 Lora,Georgia,serif;margin:0 0 6px">Big companies: who won what from the government?</h2><p style="font:17px/1.5 \'Source Sans 3\',sans-serif;color:var(--muted);margin:0 0 14px;max-width:70ch">Three government lists, with winners large and small. Winning is not evidence of wrongdoing.</p>'+HVIZ+f'<p style="font:700 17px/1.4 \'Source Sans 3\',sans-serif"><a href="/big-companies-india/" style="color:var(--accent);display:inline-block;padding:10px 0">All the lists in tables, with sources →</a></p></div><script src="/assets/houses.js?v={HV}" defer></script><hr style="border:0;border-top:1px solid var(--border);margin:8px 20px">\n'
idx=idx[:idx.index(a0)+len(a0)]+f'<style>{ADCSS}</style>\n'+HHOME+f'<div style="padding:18px 20px 0"><h2 style="font:700 26px/1.25 Lora,Georgia,serif;margin:0 0 6px">Government projects awarded to Adani companies, 2014 to {D.year}</h2><p style="font:16px/1.5 \'Source Sans 3\',sans-serif;color:var(--muted);margin:0">{len(AW)} projects with a published value, {cr(TOT)} in all. Facts checked to {NICE}. Press play, or drag to a year.</p></div>\n'+ADANI.replace('<div class="ad-txt">','<details class="viz-more"><summary>What this counts, the land claim and sources</summary><div class="ad-txt">',1)+'</details>\n<p class="ad-txt" style="font-weight:700"><a href="/adani-contracts/">See every award in a table, with sources →</a></p>'+idx[idx.index(a1):]
open('index.html','w',encoding='utf8',newline='').write(idx)
rows=''.join(f'<tr><td>{a[0]}</td><td>{SN(a[1])}</td><td>{a[2]}<br><span class="src">{" · ".join(X(u,t) for t,u in a[7])}</span></td><td>{dict(Centre="Central government",State="State government").get(a[4],"Not clear from the report")}</td><td>{cr(a[3])}</td></tr>' for a in AW)
byS=sorted(((SN(i),sum(a[3] for a in AW if a[1]==i),sum(a[1]==i for a in AW)) for i in used),key=lambda r:-r[1])
run=0; yr=''
for y in range(2014,D.year+1):
    v=sum(a[3] for a in AW if a[0]==y); run+=v; yr+=f'<tr><td>{y}</td><td>{cr(v) if v else "None found"}</td><td>{cr(run) if run else "₹0"}</td></tr>'
P.insert(1,dict(slug='adani-contracts',crumb='Adani contracts by state',wide=1,
 title='Adani Government Projects in India: State-Wise List Since 2014',
 desc=f'{len(AW)} government projects awarded to Adani companies since 2014, worth {cr(TOT)}. State-wise list and map, showing which party governed each state, with sources.',
 h1='Adani’s government projects in India since 2014, state by state',
 lead=f'We found {len(AW)} government awards with a published value, {cr(TOT)} in all. The value is the published size of each project, not money paid to the company.',
 body=f'<style>{ADCSS}</style>'+ADANI+f'<section><h2>Total by state</h2><table><thead><tr><th>State</th><th>Awards</th><th>Value</th></tr></thead><tbody>'+''.join(f'<tr><td>{n}</td><td>{c}</td><td>{cr(v)}</td></tr>' for n,v,c in byS)+f'<tr><td><b>Total</b></td><td><b>{len(AW)}</b></td><td><b>{cr(TOT)}</b></td></tr></tbody></table></section><section><h2>Total by year</h2><table><thead><tr><th>Year</th><th>Awarded</th><th>Running total</th></tr></thead><tbody>{yr}</tbody></table></section><section><h2>Every award we counted</h2><div class="viz-tb"><table class="aw"><thead><tr><th>Year</th><th>State</th><th>Project and source</th><th>Awarded by</th><th>Value</th></tr></thead><tbody>{rows}</tbody></table></div></section><p class="src">Map outline: {X("https://github.com/VictorCazanave/svg-maps","svg-maps by Victor Cazanave")}, CC BY 4.0, simplified. Colours show who was in government on 31 December each year; an award can predate a change of government in the same year.</p><script src="/assets/adani.js?v={AV}" defer></script>',
 faq=[('How many contracts has Adani got since 2014?',f'No public list gives the full number. We could confirm {len(AW)} awards with a published value, worth {cr(TOT)}.'),('Is Adani the only company you cover?','No. <a href="/big-companies-india/">Our page on big companies</a> shows every winner in three government lists, including Reliance Jio, Airtel, Tata, GMR and Micron.')]))
P.insert(1,dict(slug='big-companies-india',crumb='Big companies and the government',wide=1,pub='2027-01-01',
 title='Big Companies in India: Who Won Airwaves, Airports, Chip Plants',
 desc='Every winner in three government lists: the 2022 5G airwaves auction, privately run airports and approved chip plants. Jio, Airtel, Adani, GMR, Tata and more.',
 h1='Big companies and the government: who won what',
 lead=f'To be fair to every company, we use full government lists, not companies picked by us. Each list shows winners large and small, and says if anything is left out.',
 body=f'<style>{ADCSS}</style><p class="ad-note"><b>Read this first.</b> The three lists measure different things, so do not add them together. Airwaves are money paid to the government. Chip plants are planned investment. Airports are a simple count. Winning is not evidence of wrongdoing.</p>'+HVIZ+HTAB+f'<section id="not-here"><h2>What is not here yet</h2><p>Highway contracts, power lines, coal blocks, defence orders and company donations to parties are not included. We will add a list only when we can show every winner in it. Adani also has <a href="/adani-contracts/">its own list of projects</a>, because its awards are spread over many sectors and no official list brings them together.</p></section><script src="/assets/houses.js?v={HV}" defer></script>',
 faq=[('Who won the most in the 2022 5G auction?','Reliance Jio, with ₹88,078 crore of ₹1,50,173 crore in all. Bharti Airtel was second with ₹43,084 crore.'),('Who runs the most airports in India among private companies?','By our count Adani runs eight and GMR five of the 18 listed here. GMR’s include Delhi and Hyderabad.')]))
# ---------- Four infographics: homepage tabs and their own pages ----------
import viz_data as VD
# the stairs and the candles read the homepage tables, so there is one place to edit
STAIR=[]; left=dict(VD.STAIRS)
for r in table('case-status'):
    h,m,_,_=split(r[0]); _,_,b,s=split(r[2]); key=next(k for k in left if h.startswith(k)); k,step,peak,ppl,tag=left.pop(key)
    STAIR.append(dict(k=k,f=h,s=step,h=peak,p=ppl,g0=tag,t=text(r[3]),y=m[0],c=text(r[1]),d=b,r=s))
assert not left,left
STAIR.sort(key=lambda x:[1,2,3,0].index(x['s']))
CAND=[]
for n,m,g,res,e,hp,st,o,S in W: CAND.append(dict(n=n,y=VD.CANDLE_YEAR.get(n) or int(re.search(r'(19|20)\d\d',m)[0]),d=int(g=='died'),r=res,m=m,e=e,w=hp+(f' {o}' if n=='Rajeev Pratap' else ''),u=f'/whistleblowers-india/#{slug(n)}'))
for r in RT:
    h,m,_,_=split(r[0]); _,_,b,s=split(r[2]); CAND.append(dict(n=h,y=int(re.findall(r'20\d\d',m[1])[-1]),d=1,r='Killed',m=' · '.join(m),e=text(r[1]),w=text(BeautifulSoup(b,'html.parser')).split(' Case:')[0]+' <b>Linked to RTI work?</b> '+text(r[3]),u=f'/rti-activists-killed/#{slug(h)}',o=-1))
RO=len(RT)
for i,c in enumerate(CAND): c['k0']=VD.CANDLE_NAME.get(c['n'],c['n'].split()[-1])
rt=[c for c in CAND if 'o' in c][::-1]; CAND=[c for c in CAND if 'o' not in c]+rt
[c.pop('o',None) for c in CAND]; CAND.sort(key=lambda c:c['y'])
vj=open('tools/viz.js',encoding='utf8').read().replace('__DATA__',json.dumps(dict(exams=VD.EXAMS,states=VD.STATES,debt=VD.DEBT_TOTAL,debtp=[22.0,21.7,23.7,25.1,25.1,25.3,26.6,31.0,29.1,28.2,28.1,28.4,29.2],money=VD.MONEY,tax=VD.TAX,protest=VD.PROTEST,voters=VD.VOTERS,referee=VD.REFEREE,stairs=STAIR,candles=CAND),ensure_ascii=False,separators=(',',':')))
open('assets/viz.js','w',encoding='utf8').write(vj); VV=hashlib.md5(vj.encode()).hexdigest()[:8]
VIZ=lambda k:f'<div class="iwv" data-viz="{k}" data-v="{VV}"><noscript>The animation needs JavaScript. The figures are in the tables below.</noscript></div>'
RUN=f'<script src="/assets/viz.js?v={VV}" defer></script>'
SRC=lambda *a:'<p class="ad-src">Sources: '+' · '.join(X(u,t) for t,u in a)+'</p>'
lakh=lambda v:f'{v/100:.2f} crore' if v>=100 else f'{v:g} lakh'
VCSS="""<style>.viz-pg{margin:0 20px 16px;font:700 17px/1.4 'Source Sans 3',sans-serif}.viz-pg a{color:var(--accent,#8a3a31);display:inline-block;padding:10px 0}.iwv{padding:14px 20px}.iwv:not([data-on]){min-height:760px}main .iwv{padding:0 0 8px}.viz-h{padding:18px 20px 0}.viz-h h2{font:700 26px/1.25 Lora,Georgia,serif;margin:0 0 6px}.viz-h p{font:17px/1.5 'Source Sans 3',sans-serif;color:var(--muted,#5c5348);margin:0;max-width:70ch}details.viz-more{margin:8px 20px 24px;border-top:1px solid var(--border,#ddd5c9)}details.viz-more>summary{cursor:pointer;font:700 17px/1.4 'Source Sans 3',sans-serif;color:var(--accent,#8a3a31);padding:14px 0;min-height:44px}#pane-tax details.viz-more{margin:8px 0 24px}#pane-tax details.viz-more>summary{padding:14px 20px}.viz-more .ad-txt{padding:0!important}.viz-tb{overflow-x:auto}</style>"""
PG={'VOTERS':('voter-list-revision-sir','Voter-list revision, state by state: numbers and sources'),'REFEREE':('gyanesh-kumar-supreme-court-case','The Supreme Court cases about Gyanesh Kumar'),'STAIRS':('politicians-corruption-cases','Politicians’ corruption cases: where each one stands'),'CANDLES':('whistleblowers-india','All 14 whistleblower cases in full'),'EXAMS':('exam-paper-leaks-india','Full list of exam paper leaks in India since 2021'),'MONEY':('political-party-income-india','BJP and Congress income by year, with electoral bonds'),'DEBT':('state-debt-india','Debt of every Indian state, 2014 to 2026'),'RIGHTS':('protest-detentions-india','Protest detentions in India: numbers and sources')}
def block(mark,h,p,k,more,label):
    global idx
    a0,a1=f'<!--{mark}:START-->',f'<!--{mark}:END-->'; assert idx.count(a0)==idx.count(a1)==1
    idx=idx[:idx.index(a0)+len(a0)]+VCSS+f'<div class="viz-h"><h2>{h}</h2><p>{p}</p></div>\n'+VIZ(k)+(f'\n<details class="viz-more"><summary>{label}</summary>{more}</details>' if more else '')+(f'\n<p class="viz-pg"><a href="/{PG[mark][0]}/">{PG[mark][1]} →</a></p>' if mark in PG else '')+idx[idx.index(a1):]
tb=lambda head,rows:'<div class="viz-tb"><table class="ctable"><thead><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr></thead><tbody>'+rows+'</tbody></table></div>'
NLU='https://www.newslaundry.com/amp/story/2024/07/31/10-years-89-paper-leak-cases-48-retests-from-centre-to-states-few-plugs-for-a-leaky-record'
EXTXT=f"""<div class="ad-txt"><h2>What this counts</h2>
<ul><li><b>Counted:</b> {len(VD.EXAMS)} exams held or due since 2021 that were cancelled or scrapped after a leak, rigging or alleged irregularities, where a report gave a headcount. Together that is about <b>{lakh(VD.EX_TOTAL)} candidate entries</b>. This is not the number of different people: someone who sat two of these exams is counted twice.</li>
<li><b>Headcounts are not all alike.</b> Some reports count people who sat the exam, others count people who applied.</li>
<li><b>The true number is higher.</b> Newslaundry found 89 suspected leaks in ten years to July 2024, touching about 6.5 crore candidates.</li>
<li><b>Cancelled, but no headcount we could confirm:</b> Haryana police constable (2021), Rajasthan’s REET Level-2 (2021), three Uttarakhand exams held in 2021, and two Telangana engineering and accounts exams (2023).</li></ul>
<h2>Well-known cases left out</h2>
<ul><li><b>NEET-UG 2024.</b> More than 23 lakh sat it. Police made arrests over a leak in Bihar and Jharkhand, but the Supreme Court did not order a full re-exam.</li>
<li><b>UGC-NET June 2024.</b> It was cancelled the day after more than 9 lakh people sat it. The CBI later found no leak: the screenshot behind the scare was doctored.</li>
<li><b>Jharkhand, August 2026.</b> The state cancelled 22 past exams after protests. In November the High Court struck down the cancellation of one of them, the 2024 graduate-level exam.</li></ul>
<h2>Which governments</h2><p>Leaks have happened under many parties. Of the 68 state-level cases Newslaundry counted, 41 were in places the BJP-led NDA governed. The rest were under others, including the Congress, the Samajwadi Party, the BRS and the Trinamool Congress.</p>
{SRC(('Newslaundry',NLU),('The Tribune on NEET 2024 and others','https://www.tribuneindia.com/news/india/not-just-2026-neet-over-90-exam-leaks-irregularities-reported-in-two-decades/'),('Careers360 on NEET 2024 numbers','https://news.careers360.com/neet-ug-2024-ugc-net-nta-high-level-committee-study-functioning-bihar-police-paper-leak-dharmendra-pradhan'),('The Tribune on UGC-NET','https://www.tribuneindia.com/news/india/no-proof-of-ugc-net-leak-cbi-closes-case'),('ThePrint on UGC-NET','https://theprint.in/india/education/cbi-report-ugc-net-case-lets-off-juvenile-after-counselling/2470125'),('PTI on Jharkhand','https://news.careers360.com/jharkhand-high-court-quashes-govts-decision-cancel-jssc-cgl-exam-2024/amp'),('Deccan Herald on Uttarakhand','https://www.deccanherald.com/amp/story/india/three-government-recruitment-exams-cancelled-in-uttarakhand-1176788.html'),('The Tribune on Haryana','https://www.tribuneindia.com/news/haryana/police-job-paper-leaked-hssc-cancels-exams-294639'),('Careers360 on REET','https://news.careers360.com/reet-2021-rajasthan-govt-cancels-level-2-exam/amp'))}
<h2>Every exam we counted</h2></div>"""+tb(['Year','Exam','Where','Candidates','Type','What happened'],''.join(f'<tr><td>{e[0]}</td><td><b>{e[1]}</b></td><td>{e[2]}</td><td>{lakh(e[3])}</td><td>{VD.kind(e)}</td><td>{e[4]}<br>'+' · '.join(X(u,t) for t,u in e[5])+'</td></tr>' for e in reversed(VD.EXAMS)))
DEBTTXT=f"""<div class="ad-txt"><h2>How to read it</h2>
<ul><li><b>Size</b> is how much the state owes in rupees. <b>Height</b> is that debt compared with the state’s whole economy for a year. At 40%, a state owes ₹40 for every ₹100 its economy makes.</li>
<li>A big state can owe a lot and still float low. Maharashtra owes the second-largest amount but sits near the bottom, because its economy is so large.</li>
<li>Total state debt went from {cr(round(VD.DEBT_TOTAL[0]))} in March 2014 to a planned {cr(round(VD.DEBT_TOTAL[-1]))} in March 2026, about {VD.DEBT_TOTAL[-1]/VD.DEBT_TOTAL[0]:.1f} times. Compared with the size of the economy it rose from 22% to 29.2%, with a peak of 31% in March 2021, the Covid year.</li>
<li>2025 is a revised estimate and 2026 a budget plan. Final figures may differ. Andhra Pradesh’s 2014 figure is from before Telangana was split off, so its fall in 2015 is not a real cut in debt. Telangana is compared with 2016, its first year with both figures.</li>
<li>Debt can pay for roads and schools as well as subsidies. This chart does not show what the money was spent on.</li></ul>
{SRC(('RBI, State Finances 2025-26, Statement 19 (rupees)','https://rbi.org.in/scripts/PublicationsView.aspx?id=23728'),('RBI, Statement 20 (share of the economy)','https://rbi.org.in/scripts/PublicationsView.aspx?id=23729'))}<h2>Every state</h2></div>"""+tb(['State','Owed, March 2014','Owed, March 2026 (plan)','Share of economy, 2014','Share of economy, 2026'],''.join(f"<tr><td><b>{s['n']}</b></td><td>{cr(s['d'][0]) if s['d'][0] else 'Not yet formed'}</td><td>{cr(s['d'][12])}</td><td>{str(s['p'][0])+'%' if s['p'][0] else '15.7% (2016)'}</td><td>{s['p'][12]}%</td></tr>" for s in sorted(VD.STATES,key=lambda s:-s['p'][12])))
bt=sum(v[0] for v in VD.MONEY.values()); it=sum(v[2] for v in VD.MONEY.values()); bb=sum(v[1] for v in VD.MONEY.values()); ib=sum(v[3] for v in VD.MONEY.values())
MONTXT=f"""<div class="ad-txt"><h2>What this counts</h2>
<ul><li>It is each party’s total declared income, from the audited accounts it gives the Election Commission, as compiled by the Association for Democratic Reforms (ADR). Over 11 years that is <b>{cr(round(bt))}</b> for the BJP and <b>{cr(round(it))}</b> for the Congress, about {bt/it:.0f} to 1.</li>
<li><b>Income is not only donations.</b> It also includes things like bank interest, membership fees and coupon sales.</li>
<li><b>The jars show money coming in, not what is left.</b> Parties also spent much of it.</li>
<li><b>Electoral bonds</b> let people and companies give without the public being told who paid. They ran from 2018 until the Supreme Court struck them down in February 2024. They made up {cr(round(bb))} of the BJP’s income and {cr(round(ib))} of the Congress’s.</li>
<li>Only these two parties are drawn, because we could confirm every year for both. All six national parties are in the table for 2024-25 below. Regional parties used bonds heavily too: in 2023-24 the Trinamool Congress received ₹612.42 crore through them and the BRS ₹495.52 crore.</li>
<li>A large income is not evidence of wrongdoing. Accounts for 2025-26 are not included yet.</li></ul>
{SRC(('ADR, 2024-25','https://adrindia.org/content/Analysis-of-income-and-expenditure-of-National-Parties-FY-2024-25'),('ThePrint, 2023-24','https://theprint.in/india/bjp-tops-income-list-of-national-parties-for-fy-2023-24-with-rs-4340-47-cr-adr/2498868'),('Deccan Herald, 2022-23','https://www.deccanherald.com/amp/story/india%2Fnational-parties-declare-income-of-rs-3077-crore-in-2022-23-bjp-has-highest-share-2914175'),('ADR, 2020-21 and 2021-22','https://adrindia.org/node/90388'),('ADR, 2019-20','https://groups.google.com/g/national-ew-news/c/xGdPT44PWsM'),('2017-18 and 2018-19','https://inkl.com/news/electoral-bonds-worth-over-16k-crore-sold-so-far-bjp-got-in-excess-of-6-5k-crore-till-last-fiscal'),('ADR, 2016-17','https://adrindia.org/index.php/node/62201'),('ADR, 2014-15 and 2015-16','https://adrindia.org/node/55115'),('ADR, bonds by year','https://www.adrindia.org/sites/default/files/Part_5_Data_on_Party-Wise_Donations_from_Electoral_Bonds.pdf'),('Deccan Herald, regional parties','https://www.deccanherald.com/amp/story/india%2F40-regional-parties-declare-rs-2532-cr-income-in-fy-23-24-says-adr-report-3721590'))}<h2>All six national parties, 2024-25</h2></div>"""+tb(['Party','Declared income','Declared spending'],''.join(f'<tr><td><b>{k}</b></td><td>₹{v[0]:,.2f} crore</td><td>₹{v[1]:,.2f} crore</td></tr>' for k,v in VD.NATIONAL.items()))+'<div class="ad-txt">'+SRC(('ADR report, 2024-25','https://adrindia.org/content/Analysis-of-income-and-expenditure-of-National-Parties-FY-2024-25'),('The Telegraph on CPI(M), BSP and NPP','https://adrindia.org/index.php/node/97960'),('ADR coverage, all six parties','https://adrindia.org/index.php/node/97958'))+'<h2>BJP and Congress, year by year</h2></div>'+tb(['Year','BJP income','of which bonds','Congress income','of which bonds'],''.join(f'<tr><td><b>{y}</b></td><td>{cr(round(v[0]))}</td><td>{cr(round(v[1])) if v[1] else "None"}</td><td>{cr(round(v[2]))}</td><td>{cr(round(v[3])) if v[3] else "None"}</td></tr>' for y,v in VD.MONEY.items()))
EL='Explanation, full table and sources'
block('EXAMS','Exams cancelled since 2021 after leaks or irregularities',f'{len(VD.EXAMS)} exams and about {lakh(VD.EX_TOTAL)} candidate entries. Each bubble is 50,000 entries. One person can be counted more than once.','exams',EXTXT,EL)
block('MONEY','Political party income: BJP and Congress, 2014-15 to 2024-25','Each coin is ₹50 crore of declared income. Dark coins came through electoral bonds. Income is not proof of wrongdoing.','money',MONTXT,EL)
block('DEBT','State debt: rupees owed and share of the economy','A bigger balloon means more money owed. A higher one means more debt compared with that state’s economy.','debt',DEBTTXT,EL)
block('TAX','Income tax: of every 100 people who file, how many owe tax?','Watch how the split changed from 2019-20 to 2024-25. This shows how many owe tax, not how much each person pays.','tax','','')
cro=lambda v:f'{v/100:.2f} crore' if v>=100 else f'{v:.1f} lakh'
NV=len(VD.VOTERS); GAP=VD.VB-VD.VF; TOPV=sorted(VD.VOTERS,key=lambda v:-(v[2]-v[4])/v[2])
VOTXT=f"""<div class="ad-txt"><h2>What this counts</h2>
<ul><li>The Election Commission is rebuilding voter lists in a drive called the Special Intensive Revision, or SIR. These are the {NV} states with more than 50 lakh voters that had published a final list by 31 December 2026.</li>
<li><b>It is a net change.</b> Together their lists went from {cro(VD.VB)} names to {cro(VD.VF)}. That is {cro(GAP)} fewer, about {GAP/VD.VB*100:.0f} in every 100. New voters are already added in, so more names than this were removed.</li>
<li><b>Fewer names does not mean that many real voters lost their vote.</b> The Commission says the names removed were people who had died, moved, could not be found or were listed twice. Anyone left out can apply again.</li>
<li><b>Critics say real voters were dropped too</b>, and that the burden of proof fell on voters. No official count shows how many eligible people were left out.</li>
<li>The Supreme Court upheld the Commission’s power to run the revision in Bihar on 27 May 2026, with safeguards.</li>
<li><b>Not included:</b> Maharashtra and Delhi, where final lists are due on 1 February 2027, smaller states and territories, and places where the drive has not been held. In Maharashtra the draft list was 2.07 crore names shorter than before, about 21 in every 100.</li>
<li><b>West Bengal needs care.</b> The list published on 28 February 2026 had 7.04 crore names, and about 60 lakh of those were still being decided. We use the later figure of about 6.77 crore, after the hearings.</li>
<li><b>Totals are added from the unrounded figures we hold.</b> If you add up the rounded numbers in the table you may be out by a lakh or two. Bihar, Rajasthan, West Bengal, Uttar Pradesh, Odisha and Jharkhand were published or reported as rounded figures.</li></ul>
{SRC(('Business Standard, first 13 states and territories',VD._BS[1]),VD._DH,('NewsBytes on Maharashtra','https://www.newsbytesapp.com/news/india/now-2-crore-names-dropped-after-maharashtra-sir/story'),('Times Indian on the February dates','https://www.timesindian.com/india/voter-list-name-search-delhi-maharashtra-get-new-sir-final-list-date'))}<h2>Every state we counted</h2></div>"""+tb(['State','Before','Draft list','Final list','Change'],''.join(f"<tr><td><b>{v[0]}</b><br>{v[5]}</td><td>{cro(v[2])}</td><td>{cro(v[3])}</td><td>{cro(v[4])}</td><td>{-(v[2]-v[4])/v[2]*100:.1f}%<br>"+' · '.join(X(u,t) for t,u in v[6])+'</td></tr>' for v in TOPV))
block('VOTERS',f'Voter-list revision: the net change in {NV} large states',f'Together the lists are {GAP/VD.VB*100:.1f}% shorter than before. A name removed is not proof that an eligible voter lost the vote.','voters',VOTXT,EL)
block('REFEREE','How Election Commissioners are chosen','Who sat on the selection panel, and how that changed between 2023 and 2025.','referee','','')
block('STAIRS','Politicians’ corruption cases: the current stage','Politicians from several parties, and one former judge. Each stands at the stage the case has reached. A charge is not a conviction.','stairs','','')
block('CANDLES','People who reported wrongdoing, and what happened to them',f'{len(CAND)} people, one candle each. A death on this list is not proof that it was linked to what they reported.','candles',f"""<div class="ad-txt"><ul><li>This joins two lists on this site: {len(W)} whistleblowers since 2003, and {N} RTI activists killed since March 2025. {sum(c['d'] for c in CAND)} of the {len(CAND)} died.</li><li><b>A candle that went out does not prove the person was killed for speaking up.</b> In several cases police blame an accident, or a family, land or money dispute. Each card says so where it was reported.</li><li>Many more cases exist. We list only those we could check in more than one report.</li></ul></div>""",'How these people were chosen')
nws=lambda L:'<ul class="rn">'+''.join(f'<li><span class="rd">{d}</span><div><b>{h}</b><p>{t}</p><small>'+' · '.join(X(u,n) for n,u in S)+'</small></div></li>' for d,h,t,S in L)+'</ul>'
RCSS="""<style>.rn{list-style:none;margin:0;padding:0;font:17px/1.5 'Source Sans 3',system-ui,sans-serif;color:var(--ink,#1c1917)}.rn li{display:grid;grid-template-columns:92px 1fr;gap:12px;padding:14px 0;border-top:1px solid var(--border,#ddd5c9)}.rn .rd{font-weight:700;color:var(--accent,#8a3a31)}.rn b{font:700 18px/1.3 Lora,Georgia,serif}.rn p{margin:4px 0;max-width:70ch;font-size:16px}.rn small{font-size:14px}.rn a{color:var(--accent,#8a3a31)}.rn-w{padding:4px 20px 0}main .rn-w{padding:0}.rn-w h2{font:700 22px/1.3 Lora,Georgia,serif;margin:14px 0 10px}@media(max-width:520px){.rn li{grid-template-columns:1fr;gap:2px}}</style>"""
RN=RCSS+f'<div class="rn-w"><h2>Latest, as of {NICE}</h2>{nws(VD.RIGHTS[:7])}</div>'
RHOW=f"""<div class="ad-txt"><h2>What the graphic counts</h2><ul><li>People detained or arrested at six protests since October 2026 where a report gave a number. It is not every protest.</li><li><b>Detained is not the same as convicted, or even charged.</b> Most were held for hours and let go. We could not confirm that everyone held in Delhi on 10 October was released.</li><li><b>Counts differ.</b> Police figures are usually lower than those of reporters and organisers. We show the lowest and the highest.</li><li><b>Why police say they acted:</b> no permission was given, or orders banning gatherings were in force. In Siang, police cite arson and attacks on offices.</li></ul></div>"""
block('RIGHTS','Protest detentions since October 2026','Six protests where a report gave a number, and how many people police held at each.','protest','','')
a1='<!--RIGHTS:END-->'; idx=idx.replace(a1,RN+f'<details class="viz-more"><summary>Earlier updates, October to early December</summary><div class="rn-w" style="padding:0">{nws(VD.RIGHTS[7:])}</div></details><details class="viz-more"><summary>How the detentions were counted</summary>{RHOW}</details>'+a1,1)
open('index.html','w',encoding='utf8',newline='').write(idx)
def vpage(slug,crumb,title,desc,h1,lead,k,body,faq): return dict(slug=slug,crumb=crumb,wide=1,title=title,desc=desc,h1=h1,lead=lead,body=f'<style>{ADCSS}</style>'+VCSS+VIZ(k)+'<div>'+body+'</div>'+RUN,faq=faq)
S5=sorted(VD.STATES,key=lambda s:-s['p'][12])
for p_,k_ in (('politicians-corruption-cases','stairs'),('whistleblowers-india','candles'),('gyanesh-kumar-supreme-court-case','referee')):
    q=next(p for p in P if p['slug']==p_); q['wide']=1; q['body']=f'<style>{ADCSS}</style>'+VCSS+VIZ(k_)+q['body']+RUN
P[2:2]=[vpage('voter-list-revision-sir','Voter-list revision (SIR)','SIR Voter List: Names Removed State by State, Final Rolls 2026',f'Voter lists in {NV} large Indian states lost {cro(GAP)} names after the SIR. Before, draft and final numbers for each state, with sources.','SIR: how much did each state’s voter list shrink?',f'In the {NV} large states with a final list, voter rolls went from {cro(VD.VB)} names to {cro(VD.VF)}, which is {cro(GAP)} fewer.','voters',VOTXT,[('Which state’s voter list shrank the most?',f'{TOPV[0][0]}, by {(TOPV[0][2]-TOPV[0][4])/TOPV[0][2]*100:.1f}%. In numbers it was Uttar Pradesh, with about 2.04 crore fewer names.'),('What does SIR stand for?','Special Intensive Revision. Officials visit homes and rebuild the voter list, instead of only updating the old one.'),('My name is missing. What can I do?','You can apply to be added with Form 6, online at voters.eci.gov.in or through your booth-level officer. The national voter helpline is 1950.')]),
 vpage('protest-detentions-india','Protest detentions','Protest Detentions in India Since October 2026: Numbers and Sources',f'Between {VD.P_LOW:,} and {VD.P_HIGH:,} people were detained or arrested at six protests in India since October 2026. Animated chart, latest rights news and sources.','Protest detentions in India since October 2026',f'Police held between {VD.P_LOW:,} and {VD.P_HIGH:,} people at the six protests we could count. The gap comes mostly from 10 October in Delhi, where reports range from about 1,000 to 7,000.','protest',RN+RHOW+'<h2>Earlier updates</h2>'+nws(VD.RIGHTS[7:]),[('Is Jantar Mantar still a protest site?','No. Delhi Police took it off the approved list in October 2026. The change is being challenged in court.')]),
 vpage('exam-paper-leaks-india','Exam paper leaks',f'Paper Leaks in India 2021 to {D:%Y}: List of Exams Cancelled',f'{len(VD.EXAMS)} exams cancelled since 2021 after paper leaks or irregularities, with about {lakh(VD.EX_TOTAL)} candidate entries. Chart and full list by state and year, with sources.','Paper leaks in India since 2021: the exams cancelled',f'We found {len(VD.EXAMS)} exams cancelled since 2021 after a leak, rigging or alleged irregularities, where a headcount was published. Together that is about {lakh(VD.EX_TOTAL)} candidate entries. One person can be counted more than once.','exams',EXTXT,[('Which exam leak hit the most people?','The Uttar Pradesh police constable exam of February 2024. More than 48 lakh candidates sat it before it was cancelled.'),('Was UGC-NET 2024 really leaked?','The exam was cancelled, but the CBI later closed the case after finding no leak.')]),
 vpage('state-debt-india','State debt','State-Wise Debt in India 2026: List and Debt-to-GDP Ratio',f'State-wise debt list for India, 2014 to 2026: how much each state owes in rupees and as a share of its economy (debt to GDP). Chart and table from RBI figures.','State-wise debt in India: how much does each state owe?',f'State debt went from {cr(round(VD.DEBT_TOTAL[0]))} in 2014 to a planned {cr(round(VD.DEBT_TOTAL[-1]))} in 2026. These are the Reserve Bank of India’s own figures.','debt',DEBTTXT,[('Which state has the heaviest debt?',f"Compared with its economy, {S5[0]['n']}, at {S5[0]['p'][12]}% in the 2026 budget plan. Among larger states it is Punjab, at 46.4%. In rupees, Tamil Nadu owes the most."),('Which state has the lightest debt?',f"Compared with its economy, {S5[-1]['n']}, at {S5[-1]['p'][12]}%.")]),
 vpage('political-party-income-india','Political party income','BJP Income 2014 to 2025 vs Congress, With Electoral Bonds',f'BJP declared {cr(round(bt))} in income from 2014-15 to 2024-25, the Congress {cr(round(it))}. Animated chart, electoral bond money and sources.','BJP and Congress income since 2014: how much money came in',f'From 2014-15 to 2024-25 the BJP declared {cr(round(bt))} in income and the Congress {cr(round(it))}.','money',MONTXT,[('How much did the BJP get from electoral bonds?',f'{cr(round(bb))} between 2017-18 and 2023-24, by its audited accounts.'),('How much did the Congress get?',f'{cr(round(ib))} over the same years.')])]
ABOUT=dict(slug='about',crumb='About IndiaWatch',type='AboutPage',
 title='About IndiaWatch.net: What We Track and How We Source It',
 desc='IndiaWatch.net is an independent website tracking corruption cases, RTI activists killed and public accountability in India. How entries are chosen, sourced and worded.',
 h1='About IndiaWatch',
 lead='IndiaWatch (indiawatch.net) is an independent website that tracks corruption and public accountability in India. It carries no ads and has no paywall.',
 body='''<section><h2>What we track</h2><ul><li><a href="/corruption-cases/">New corruption cases</a> brought by agencies such as the CBI and the ED, and audit findings.</li><li><a href="/politicians-corruption-cases/">Where cases against politicians stand</a>, across parties.</li><li><a href="/rti-activists-killed/">RTI activists who were killed</a>, and what they had asked about.</li><li><a href="/whistleblowers-india/">Whistleblowers</a> who were killed, suspended, transferred or arrested.</li><li><a href="/big-companies-india/">Big companies</a> and what they won from the government, in full lists.</li><li><a href="/adani-contracts/">Adani’s government contracts</a>, by state and year.</li><li><a href="/exam-paper-leaks-india/">Exam paper leaks</a>, <a href="/state-debt-india/">state debt</a> <a href="/political-party-income-india/">party income</a> and <a href="/protest-detentions-india/">protest detentions</a>.</li><li><a href="/voter-list-revision-sir/">Voter-list revision</a>, state by state.</li><li>Income tax, courts and government advertising, on the <a href="/">homepage</a>.</li></ul></section>
<section><h2>How entries are written</h2><ul><li>Case entries and data tables link to the reports they rely on, so you can check them.</li><li>An allegation is called an allegation. An arrest or a charge is not a conviction.</li><li>Where the accused or the government has replied and the reply was reported, we aim to include it.</li><li>Lists may be incomplete. Each topic page shows the date its facts were checked to.</li><li>Mistakes are listed on the <a href="/corrections/">corrections page</a>.</li></ul></section>
<section><h2>Other sites with similar names</h2><p>IndiaWatch.net is not connected with other websites or companies that use the name India Watch.</p></section>''',faq=[])
P.append(ABOUT)
CSVS=[('big-companies','Winners in three government lists'),('exams-cancelled-since-2021','Exams cancelled since 2021'),('voter-list-revision','Voter-list revision by state'),('party-income','BJP and Congress income by year'),('national-parties-2024-25','National parties, 2024-25'),('state-debt','State debt, 2014 to 2026'),('adani-projects','Government projects awarded to Adani companies')]
import quotes as QT
_mix=[]
for i in range(max(len(QT.QUOTES),len(QT.OWN))):
    if i<len(QT.QUOTES): _mix.append(dict(q=QT.QUOTES[i][0],a=QT.QUOTES[i][1],w=QT.QUOTES[i][2],u=QT.QUOTES[i][3]))
    if i<len(QT.OWN): _mix.append(dict(q=QT.OWN[i][1],a='IndiaWatch',w='our own line on '+QT.OWN[i][0].lower(),u=''))
P.append(dict(slug='quotes-on-democracy',crumb='Words on democracy and freedom',pub='2027-01-01',
 title='Quotes on Democracy, Freedom and Dissent, With Sources',
 desc='Real quotes on democracy, free speech and dissent from Ambedkar, Tagore, Gandhi, the Supreme Court and others, each traced to its source.',
 h1='Words on democracy, free thought and dissent',
 lead='Many famous quotes online were never said by the person named. Each one here links to a source for the words. The lines in the second list are ours, and we sign them.',
 body='<section id="quotes"><h2>Quotes we could trace</h2>'+''.join(f'<blockquote style="margin:0 0 26px;padding:2px 0 2px 16px;border-left:3px solid #95483f"><p style="font:italic 20px/1.5 Lora,Georgia,serif;margin:0 0 6px">“{q}”</p><p class="meta" style="margin:0"><b>{w}</b>, {c} (<a href="{u}" rel="noopener">source</a>)</p></blockquote>' for q,w,c,u in QT.QUOTES)+'</section>'
  '<section id="ours"><h2>Lines by IndiaWatch</h2><ul>'+''.join(f'<li><b>{t}.</b> {q}</li>' for t,q in QT.OWN)+'</ul></section>'
  '<section id="not-used"><h2>One famous quote we removed</h2><p>“The price of liberty is eternal vigilance” is often credited to Thomas Jefferson. The foundation that runs his home, Monticello, has found <a href="https://www.monticello.org/encyclopedia/eternal-vigilance-price-liberty-spurious-quotation" rel="noopener">no evidence that he said or wrote it</a>. We used to show it under his name.</p></section>',faq=[]))
P.append(dict(slug='corrections',crumb='How we work and corrections',type='AboutPage',pub='2027-01-01',
 title='IndiaWatch Corrections, Editorial Rules and Data Downloads',
 desc='How IndiaWatch checks facts, what its labels mean, every correction made since 31 December 2026, and the data behind the charts to download.',
 h1='How we work, and what we got wrong',
 lead='The rules every entry should follow, the mistakes we have found in our own work, and the data behind the charts.',
 body=open('tools/corrections.html',encoding='utf8').read()+'<section id="data"><h2>Download the data</h2><ul>'+''.join(f'<li><a href="/assets/data/{a}.csv" download>{b}</a> (CSV)</li>' for a,b in CSVS)+'</ul></section>',faq=[]))
import csv as _csv
pathlib.Path('assets/data').mkdir(exist_ok=True)
def wcsv(n,head,rows):
    with open(f'assets/data/{n}.csv','w',encoding='utf-8-sig',newline='') as f: w=_csv.writer(f); w.writerow(head); w.writerows(rows)
U=lambda S:' | '.join(u for _,u in S)
wcsv('big-companies',['list','company','value','unit','details','sources'],[(l['h'],r[0],r[1],l['unit'],r[2],U(l['src'])) for l in HD.LISTS for r in l['rows']])
wcsv('exams-cancelled-since-2021',['year','exam','place','candidates_lakh','type','what_happened','sources'],[(e[0],e[1],e[2],e[3],VD.kind(e),e[4],U(e[5])) for e in VD.EXAMS])
wcsv('voter-list-revision',['state','before_lakh','draft_lakh','final_lakh','net_change_percent','final_list_date','note','sources'],[(v[0],v[2],v[3],v[4],round((v[4]/v[2]-1)*100,1),v[5],v[7],U(v[6])) for v in VD.VOTERS])
wcsv('party-income',['year','bjp_income_crore','bjp_bonds_crore','congress_income_crore','congress_bonds_crore'],[(y,*v) for y,v in VD.MONEY.items()])
wcsv('national-parties-2024-25',['party','income_crore','expenditure_crore'],[(k,*v) for k,v in VD.NATIONAL.items()])
wcsv('state-debt',['state']+[f'debt_crore_march_{y}' for y in range(2014,2027)]+[f'percent_of_economy_march_{y}' for y in range(2014,2027)],[(x['n'],*x['d'],*[('' if q is None else q) for q in x['p']]) for x in VD.STATES])
wcsv('adani-projects',['year','state','project','published_value_crore','awarded_by','note','sources'],[(a[0],SN(a[1]),a[2],a[3],a[4],a[6],U(a[7])) for a in AW])
CSS='''*{box-sizing:border-box}body{margin:0;background:#faf8f4;color:#1c1917;font:17px/1.65 Georgia,'Source Serif 4',serif}a{color:#8a3a31;text-underline-offset:2px}
header{background:#1c1917;padding:4px 16px}header a{display:inline-flex;align-items:center;min-height:44px;color:#fff;text-decoration:none;font-weight:700;font-size:20px}
main{max-width:720px;margin:0 auto;padding:16px 18px 40px;overflow-wrap:anywhere}h1{font-size:clamp(26px,6vw,36px);line-height:1.2;margin:8px 0 10px;text-wrap:balance}h2{font-size:21px;line-height:1.3;margin:0 0 4px}
.crumb,.meta,.src,.upd,footer,th,td{font-family:'Source Sans 3',system-ui,sans-serif;font-size:15px}.crumb,.meta,.upd,.src{color:#5c5348}.meta{margin:0 0 8px;font-weight:600}.src{margin:6px 0 0}
section{border-top:1px solid #ddd5c9;padding:20px 0 4px;scroll-margin-top:8px}section p{margin:0 0 8px}.lead{font-size:19px;line-height:1.55}
table{width:100%;border-collapse:collapse;margin:8px 0 24px}th,td{text-align:left;padding:10px 8px 10px 0;border-bottom:1px solid #ddd5c9;vertical-align:top}h3{font-size:18px;margin:16px 0 4px}
main.wide{max-width:1080px}main.wide>*:not(#adani-viz):not(.iwv){max-width:820px}main.wide>#adani-viz,main.wide>.iwv{max-width:none}td .src{font-size:14px}table.aw td{overflow-wrap:normal}table.aw td:first-child,table.aw td:last-child{white-space:nowrap}@media(max-width:480px){table.aw td,table.aw th{font-size:14px;padding-right:6px}}nav.more{border-top:3px solid #95483f;margin-top:32px;padding-top:16px}nav.more a{display:block;padding:10px 0;min-height:44px}footer{max-width:720px;margin:0 auto;padding:0 18px 40px;color:#5c5348}'''
GA=re.search(r"G-[A-Z0-9]{8,}",str(home))[0]
strip=lambda h:text(BeautifulSoup(h,'html.parser'))
esc=lambda t:html.escape(t,quote=True)
IMG=lambda p:f"{BASE}/assets/og/{p['slug']}.png?v=2" if pathlib.Path(f"assets/og/{p['slug']}.png").exists() else BASE+'/og-image.png?v=2'
DATA={'exam-paper-leaks-india':'2021/2026','state-debt-india':'2014/2026','political-party-income-india':'2014/2025','protest-detentions-india':'2026-10/2026-12','adani-contracts':'2014/2026','voter-list-revision-sir':'2025-06/2026-12'}
for p in P:
    url=f"{BASE}/{p['slug']}/"
    ld=[{"@context":"https://schema.org","@type":p.get("type","Article"),"headline":p['h1'],"description":p['desc'],"datePublished":p.get('pub','2026-12-31'),"dateModified":PUB,"inLanguage":"en-IN","image":IMG(p),"mainEntityOfPage":url,"author":{"@type":"Organization","name":"IndiaWatch","url":BASE+"/"},"publisher":{"@type":"Organization","name":"IndiaWatch","url":BASE+"/","logo":{"@type":"ImageObject","url":BASE+"/logo.png"}}},
        {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"IndiaWatch","item":BASE+"/"},{"@type":"ListItem","position":2,"name":p['crumb'],"item":url}]}]
    if p['slug'] in DATA: ld.append({"@context":"https://schema.org","@type":"Dataset","name":p['h1'],"description":p['desc'],"url":url,"temporalCoverage":DATA[p['slug']],"spatialCoverage":"India","isAccessibleForFree":True,"creator":{"@type":"Organization","name":"IndiaWatch","url":BASE+"/"},"dateModified":PUB})
    faq='<section><h2>Common questions</h2>'+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in p['faq'])+'</section>' if p['faq'] else ''
    more=''.join(f'<a href="/{o["slug"]}/">{o["crumb"]}</a>' for o in P if o is not p)
    out=f'''<!DOCTYPE html>
<html lang="en-IN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(p['title'])}</title>
<meta name="description" content="{esc(p['desc'])}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="article"><meta property="og:site_name" content="IndiaWatch"><meta property="og:title" content="{esc(p['title'])}"><meta property="og:description" content="{esc(p['desc'])}"><meta property="og:url" content="{url}"><meta property="og:image" content="{IMG(p)}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
<style>{CSS}</style>
<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{GA}');</script>
</head><body>
<header><a href="/">IndiaWatch</a></header>
<main{' class="wide"' if p.get('wide') else ''}><p class="crumb"><a href="/">Home</a> › {p['crumb']}</p>
<h1>{p['h1']}</h1><p class="upd">Facts checked to {NICE}. Page edited <time datetime="{PUB}">{PNICE}</time>. <a href="/corrections/">Corrections</a></p>
<p class="lead">{p['lead']}</p>
{p['body']}
{faq}
<nav class="more" aria-label="More from IndiaWatch"><h2>More from IndiaWatch</h2>{more}<a href="/">Homepage</a></nav></main>
<footer>Allegations are described as allegations. An arrest or a charge is not a conviction. <a href="/corrections/">How we work and corrections</a></footer>
</body></html>
'''
    d=pathlib.Path(p['slug']); d.mkdir(exist_ok=True); (d/'index.html').write_text(out,encoding='utf8')
    print(p['slug'],len(p['title']),len(p['desc']))
_f=_mix[0]
_Q=f'''<section id="iw-words" aria-labelledby="iw-words-h" style="margin:28px 20px 24px;padding:22px 20px;border-top:3px solid var(--accent);background:var(--card-bg);max-width:820px"><h2 id="iw-words-h" style="font:700 15px/1.3 'Source Sans 3',sans-serif;color:var(--muted);margin:0 0 12px">On democracy, free thought and dissent</h2><div id="iw-words-box" aria-live="polite" style="min-height:118px"><p style="font:italic 21px/1.5 Lora,Georgia,serif;color:var(--ink);margin:0 0 8px">“{_f["q"]}”</p><p style="font:16px/1.45 'Source Sans 3',sans-serif;color:var(--muted);margin:0"><b>{_f["a"]}</b>, {_f["w"]} (<a href="{_f["u"]}" target="_blank" rel="noopener" style="color:var(--accent)">source</a>)</p></div><p style="font:700 16px/1.4 'Source Sans 3',sans-serif;margin:14px 0 0;display:flex;flex-wrap:wrap;gap:8px 22px;align-items:center"><button type="button" id="iw-words-next" style="font:inherit;color:#fff;background:#95483f;border:0;border-radius:8px;padding:11px 18px;min-height:44px;cursor:pointer">Another one</button><a id="iw-words-x" href="https://x.com/intent/post" target="_blank" rel="noopener" style="color:var(--accent);padding:10px 0">Share on X</a><a href="/quotes-on-democracy/" style="color:var(--accent);padding:10px 0">All of them, with sources</a></p>
<script>(function(){{var L={json.dumps(_mix,ensure_ascii=False).replace("</","<\\/")},b=document.getElementById('iw-words-box'),x=document.getElementById('iw-words-x'),i=Math.floor((Date.now()+198e5)/864e5)%L.length;
function show(){{var o=L[i],p=b.children[0],m=b.children[1];p.textContent='“'+o.q+'”';m.textContent='';var n=document.createElement('b');n.textContent=o.a;m.append(n,', '+o.w);if(o.u){{var a=document.createElement('a');a.href=o.u;a.target='_blank';a.rel='noopener';a.textContent='source';a.style.color='var(--accent)';m.append(' (',a,')')}}
x.href='https://x.com/intent/post?text='+encodeURIComponent('“'+o.q+'” '+o.a)+'&url='+encodeURIComponent('https://indiawatch.net/quotes-on-democracy/')}}
document.getElementById('iw-words-next').onclick=function(){{i=(i+1)%L.length;show()}};show()}})();</script></section>'''
_h=open('index.html',encoding='utf8').read()
_h,_n=re.subn(r'<!--WORDS:START-->.*?<!--WORDS:END-->',lambda m:'<!--WORDS:START-->'+_Q+'<!--WORDS:END-->',_h,flags=re.S); assert _n==1
open('index.html','w',encoding='utf8').write(_h)
urls=['/']+[f"/{p['slug']}/" for p in P]
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{BASE}{u}</loc><lastmod>{PUB}</lastmod></url>\n' for u in urls)+'</urlset>\n')

# ---------- search index for the site's own search box ----------
SI=[]; seen=set(); cl=lambda t:re.sub(r'\s+',' ',t).strip()
def add(t,x,u,g,r=''):
    t=cl(t)[:110]; k=(t.lower(),u.split('#')[0])
    if len(t)>2 and k not in seen: seen.add(k); SI.append([t,cl(x)[:260],u,g,r])
for p in P:
    u=f"/{p['slug']}/"; add(p['h1'],p['title']+' '+p['desc'],u,'Page')
    b=BeautifulSoup(p['body'],'html.parser')
    for sec in b.find_all('section',id=True):
        h=sec.find(['h2','h3']); h and add(h.get_text(' '),sec.get_text(' '),u+'#'+sec['id'],p['crumb'])
    for tr in b.select('tbody tr'):
        c=[cl(td.get_text(' ')) for td in tr.find_all('td')]
        if len(c)<2: continue
        yr=re.fullmatch(r'(19|20)\d\d(-\d\d)?',c[0]); t=(c[1] if yr else c[0])
        if p['slug']=='exam-paper-leaks-india' and len(c)>2: t=f'{c[1]}, {c[2]} ({c[0]})'
        t=re.split(r'\s{2,}| Source',t)[0]
        add(t,' '.join(c),u,p['crumb'],c[1] if yr else c[0])
now=BeautifulSoup(open('index.html',encoding='utf8').read(),'html.parser')
for pane,g in(('ec','Elections'),('rights','Protest and rights'),('tax','Income tax'),('freebies','State debt'),('more','Courts and media'),('corruption','Corruption cases')):
    for tr in now.select(f'#pane-{pane} tbody tr'):
        c=[cl(td.get_text(' ')) for td in tr.find_all('td')]
        if len(c)>1:
            b=tr.find('b'); t=cl(b.get_text(' ')) if b and len(cl(b.get_text(' ')))>5 else c[0]
            add(t if not re.fullmatch(r'[\d\- ]+|\w{3} \d{4}',t) else c[1],' '.join(c),'/#'+pane,g,c[0][:60])
    for li in now.select(f'#pane-{pane} .rn li'): b=li.find('b'); add(b.get_text(),li.get_text(' '),'/#'+pane,g,cl(b.get_text())[:60])
sj=json.dumps(SI,ensure_ascii=False,separators=(',',':')); open('assets/search.json','w',encoding='utf8').write(sj)
h=open('index.html',encoding='utf8',newline='').read(); h=re.sub(r"search\.json\?v=\w*","search.json?v="+hashlib.md5(sj.encode()).hexdigest()[:8],h); open('index.html','w',encoding='utf8',newline='').write(h)
print('search entries',len(SI),len(sj)//1024,'KB')
