"""Builds the topic pages from the tables in index.html, so the homepage stays the single source.
Run from the repo root after editing index.html:  python3 tools/build_pages.py 2026-12-31"""
import sys, json, re, html, datetime, pathlib
from bs4 import BeautifulSoup
DATE=sys.argv[1]; D=datetime.date.fromisoformat(DATE); NICE=f"{D.day} {D:%B %Y}"; BASE='https://indiawatch.net'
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
 title='RTI Activists Killed in India: 2025–2026 List and What They Exposed',
 desc=f'{N} RTI activists killed in India from March 2025 to December 2026: who they were, what they exposed, arrests so far, and whether police link the killing to RTI work.',
 h1='RTI activists killed in India, 2025 to 2026',
 lead=f'We list {N} people who used the Right to Information Act and were killed between March 2025 and December 2026. Three of them died in December 2026 alone. In several cases police say the motive was a family, property or political dispute, so each entry says whether a link to RTI work is claimed.',
 body=f'<h2>The list at a glance</h2>{quick}{rti}',
 faq=[('How many RTI activists have been killed in India?',f'A Commonwealth Human Rights Initiative tracker cited in October 2025 lists 108 RTI users killed since 2005. There is no official count. ({L(OUT,"Outlook")})'),
  ('Is there a law to protect RTI activists?',f'The Whistle Blowers Protection Act got the President’s assent on 9 May 2014 but has not been brought into force. In December 2025 the government said it still needed amendments. ({L(OUT,"Outlook")})'),
  ('Why does the list start in March 2025?','We searched from January 2024 but found no 2024 killing with enough reliable detail to include. The list may be incomplete.')]),
dict(slug='corruption-cases',crumb='Latest corruption cases',
 title=f'Latest Corruption Cases in India: CBI, ED and CAG, {D:%B %Y}',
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
dict(slug='upi-merchant-fee',crumb='UPI merchant fee',
 title='UPI Merchant Fee (0.4% MDR): On Hold, Not Yet in Force',
 desc='Is UPI still free? The 0.4% merchant fee planned for 15 October 2026 was postponed and is on hold. Who would pay, how much, and what stays free.',
 h1='UPI merchant fee: is it in force?',
 lead='No. The 0.4% fee on some UPI payments to merchants was due to start on 15 October 2026. It was postponed two days before, and the Finance Ministry has told Parliament it is on hold. No new start date is known.',
 body=f'''<section><h2>What was announced</h2><ul><li>A 0.4% fee on payments above ₹2,000 to merchants, capped at ₹300.</li><li>The merchant pays, not the customer, and may not add it to the bill.</li><li>Transfers between people stay free.</li><li>Merchant payments up to ₹2,000 stay free.</li></ul>
<p class="src">Sources: {L("https://news24online.com/india/upi-mdr-charges-when-will-merchant-discount-rate-be-implemented-finance-ministry-gives-big-update/965573","News24")} · {L("https://www.caclubindia.com/articles/new-upi-rules-starting-from-15th-october-2026-complete-fee-structure-for-transactions-56345.asp","CAclubindia")} · {L("https://multipl.in/upi-mdr-charges-2026","Multipl")}</p></section>
<section><h2>Why other sites say it has started</h2><p>Several pages written before or around 15 October still say the fee is in force. They were not updated after NPCI’s steering committee put it off on 13 October.</p></section><p>{L("/#money","See the full UPI and tax breakdown on IndiaWatch")}</p>''',
 faq=[('Will I have to pay to use UPI?','No. Under the announced plan customers pay nothing, and transfers between people stay free.')]),
]
import sys as _s; _s.path.insert(0,'tools')
from whistleblowers import W
died=[w for w in W if w[2]=='died']; hurt=[w for w in W if w[2]=='hurt']
tab=lambda L_:'<table><thead><tr><th>Name</th><th>What happened</th></tr></thead><tbody>'+''.join(f'<tr><td><a href="#{slug(w[0])}">{w[0]}</a></td><td>{w[3]}</td></tr>' for w in L_)+'</tbody></table>'
ent=lambda L_:''.join(f'<section id="{slug(n)}"><h2>{n}</h2><p class="meta">{m}</p><p><b>Exposed:</b> {e}</p><p><b>What happened:</b> {h}</p><p><b>Where it stands:</b> {s}</p>'+(f'<p><b>Also on record:</b> {o}</p>' if o else '')+srcs(' · '.join(L(u,t) for t,u in S))+'</section>' for n,m,g,k,e,h,s,o,S in L_)
WORDS={5:'Five',6:'Six',7:'Seven',8:'Eight',9:'Nine',10:'Ten'}
P.insert(1,dict(slug='whistleblowers-india',crumb='Whistleblowers: what happened next',
 title='Whistleblowers in India Killed, Suspended or Arrested: The Cases',
 desc=f'{len(W)} people who exposed corruption in India and what happened to them: killed, shot, suspended, transferred, arrested or sacked. Case status and sources for each.',
 h1='They exposed corruption in India. What happened to them?',
 lead=f'{len(W)} officers, journalists and activists who exposed wrongdoing, and what followed. {WORDS[len(died)]} died. {WORDS[len(hurt)]} were shot, arrested, suspended, transferred or dismissed. One thing following another does not prove it was punishment, so each entry gives the official reason or the other side where one was reported.',
 body=f"""<h2>Those who died</h2>{tab(died)}<h2>Those who paid in other ways</h2>{tab(hurt)}
<section><h2>What the cases show</h2><ul><li><b>Two of the {WORDS[len(died)].lower()} deaths led to convictions that we could confirm.</b> One ended in acquittals, one is before a court, one was ruled an accident, and we found no outcome for one.</li><li><b>Cases against the person who spoke up often fell away.</b> Pawan Jaiswal was cleared by police, Ashok Khemka’s charge sheet was dropped, and the Supreme Court quashed charges against Dr Anand Rai.</li><li><b>It is not one party or one state.</b> The cases come from nine states and Jammu and Kashmir, under governments of different parties.</li></ul></section>
{ent(died)}{ent(hurt)}
<section><h2>RTI activists killed since 2025</h2><p>We track {N} more people on a separate page: <a href="/rti-activists-killed/">RTI activists killed in India, 2025 to 2026</a>.</p></section>""",
 faq=[('Does India have a law to protect whistleblowers?',f'There is a law, but it is not in force. The Whistle Blowers Protection Act got the President’s assent on 9 May 2014. In December 2025 the government said it still needed amendments. ({L(OUT,"Outlook")})'),
  ('How were these cases chosen?','Each has at least two published sources, and the person had raised a specific complaint about corruption or misuse of public resources. Many more cases exist. We left out those we could find in only one report.')]))
ABOUT=dict(slug='about',crumb='About IndiaWatch',type='AboutPage',
 title='About IndiaWatch.net: What We Track and How We Source It',
 desc='IndiaWatch.net is an independent website tracking corruption cases, RTI activists killed and public accountability in India. How entries are chosen, sourced and worded.',
 h1='About IndiaWatch',
 lead='IndiaWatch (indiawatch.net) is an independent website that tracks corruption and public accountability in India. It carries no ads and has no paywall.',
 body='''<section><h2>What we track</h2><ul><li><a href="/corruption-cases/">New corruption cases</a> brought by agencies such as the CBI and the ED, and audit findings.</li><li><a href="/politicians-corruption-cases/">Where cases against politicians stand</a>, across parties.</li><li><a href="/rti-activists-killed/">RTI activists who were killed</a>, and what they had asked about.</li><li><a href="/whistleblowers-india/">Whistleblowers</a> who were killed, suspended, transferred or arrested.</li><li>Elections, dissent, tax and state budgets, on the <a href="/">homepage</a>.</li></ul></section>
<section><h2>How entries are written</h2><ul><li>Entries link to the reports they rely on, so you can check them.</li><li>An allegation is called an allegation. An arrest or a charge is not a conviction.</li><li>Where the accused or the government has replied and the reply was reported, we aim to include it.</li><li>Lists may be incomplete. Each topic page shows the date it was last updated.</li></ul></section>
<section><h2>Other sites with similar names</h2><p>IndiaWatch.net is not connected with other websites or companies that use the name India Watch.</p></section>''',faq=[])
P.append(ABOUT)
CSS='''*{box-sizing:border-box}body{margin:0;background:#faf8f4;color:#1c1917;font:17px/1.65 Georgia,'Source Serif 4',serif}a{color:#8a3a31;text-underline-offset:2px}
header{background:#1c1917;padding:4px 16px}header a{display:inline-flex;align-items:center;min-height:44px;color:#fff;text-decoration:none;font-weight:700;font-size:20px}
main{max-width:720px;margin:0 auto;padding:16px 18px 40px;overflow-wrap:anywhere}h1{font-size:clamp(26px,6vw,36px);line-height:1.2;margin:8px 0 10px;text-wrap:balance}h2{font-size:21px;line-height:1.3;margin:0 0 4px}
.crumb,.meta,.src,.upd,footer,th,td{font-family:'Source Sans 3',system-ui,sans-serif;font-size:15px}.crumb,.meta,.upd,.src{color:#5c5348}.meta{margin:0 0 8px;font-weight:600}.src{margin:6px 0 0}
section{border-top:1px solid #ddd5c9;padding:20px 0 4px;scroll-margin-top:8px}section p{margin:0 0 8px}.lead{font-size:19px;line-height:1.55}
table{width:100%;border-collapse:collapse;margin:8px 0 24px}th,td{text-align:left;padding:10px 8px 10px 0;border-bottom:1px solid #ddd5c9;vertical-align:top}h3{font-size:18px;margin:16px 0 4px}
nav.more{border-top:3px solid #95483f;margin-top:32px;padding-top:16px}nav.more a{display:block;padding:10px 0;min-height:44px}footer{max-width:720px;margin:0 auto;padding:0 18px 40px;color:#5c5348}'''
GA=re.search(r"G-[A-Z0-9]{8,}",str(home))[0]
strip=lambda h:text(BeautifulSoup(h,'html.parser'))
esc=lambda t:html.escape(t,quote=True)
for p in P:
    url=f"{BASE}/{p['slug']}/"
    ld=[{"@context":"https://schema.org","@type":p.get("type","Article"),"headline":p['h1'],"description":p['desc'],"datePublished":p.get('pub','2026-12-31'),"dateModified":DATE,"inLanguage":"en-IN","image":f"{BASE}/og-image.png","mainEntityOfPage":url,"author":{"@type":"Organization","name":"IndiaWatch","url":BASE+"/"},"publisher":{"@type":"Organization","name":"IndiaWatch","url":BASE+"/","logo":{"@type":"ImageObject","url":BASE+"/logo.png"}}},
        {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"IndiaWatch","item":BASE+"/"},{"@type":"ListItem","position":2,"name":p['crumb'],"item":url}]}]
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
<meta property="og:type" content="article"><meta property="og:site_name" content="IndiaWatch"><meta property="og:title" content="{esc(p['title'])}"><meta property="og:description" content="{esc(p['desc'])}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/og-image.png"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
<style>{CSS}</style>
<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{GA}');</script>
</head><body>
<header><a href="/">IndiaWatch</a></header>
<main><p class="crumb"><a href="/">Home</a> › {p['crumb']}</p>
<h1>{p['h1']}</h1><p class="upd">Updated <time datetime="{DATE}">{NICE}</time></p>
<p class="lead">{p['lead']}</p>
{p['body']}
{faq}
<nav class="more" aria-label="More from IndiaWatch"><h2>More from IndiaWatch</h2>{more}<a href="/">Homepage</a></nav></main>
<footer>Allegations are described as allegations. Every entry links to the reports it relies on.</footer>
</body></html>
'''
    d=pathlib.Path(p['slug']); d.mkdir(exist_ok=True); (d/'index.html').write_text(out,encoding='utf8')
    print(p['slug'],len(p['title']),len(p['desc']))
urls=['/']+[f"/{p['slug']}/" for p in P]
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{BASE}{u}</loc><lastmod>{DATE}</lastmod></url>\n' for u in urls)+'</urlset>\n')
