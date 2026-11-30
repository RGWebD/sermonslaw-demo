#!/usr/bin/env python3
"""Generator for the Sermons Law, PLLC design preview (RGWebD). Writes ../site."""
import json, shutil, html, re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from icons import I
from data import *
GEN=Path(__file__).parent; OUT=GEN.parent/'site'; BR=GEN.parent/'brand'
e=lambda s: html.escape(str(s),quote=True)
OUT.mkdir(parents=True,exist_ok=True)
for p in OUT.iterdir():
    if p.name=='.git': continue
    shutil.rmtree(p) if p.is_dir() else p.unlink()
A=OUT/'assets'; shutil.copytree(GEN/'assets'/'img',A/'img'); shutil.copytree(GEN/'assets'/'fonts',A/'fonts')
for f in ['sermons-icon.svg','sermons-icon-white.svg','sermons-lockup-navy.svg','sermons-lockup-white.svg']: shutil.copy(BR/f,A/f)
shutil.copy(BR/'png/favicon.ico',OUT/'favicon.ico'); shutil.copy(BR/'png/favicon-180.png',OUT/'apple-touch-icon.png')
for f in ['favicon-32.png','favicon-512.png']: shutil.copy(BR/'png'/f,A/f)
shutil.copy(GEN/'src/styles.css',A/'styles.css'); shutil.copy(GEN/'src/script.js',A/'script.js')
SIG=(BR/'signature.svg').read_text().replace('<svg ','<svg aria-hidden="true" focusable="false" ',1)
SIG=re.sub(r'<\?xml[^>]*>','',SIG)
def dims(s,w=1600): return Image.open(A/'img'/f'{s}-{w}.webp').size
def alt(s): return PHOTOS[s]['alt']
def pic(s,sizes='(max-width:980px) 92vw, 46vw',eager=False,cls='',al=None):
    w,h=dims(s); w8,_=dims(s,800); al=alt(s) if al is None else al
    ld='fetchpriority="high" ' if eager else 'loading="lazy" '
    c=f' class="{cls}"' if cls else ''
    return f'<img src="assets/img/{s}-1600.webp" srcset="assets/img/{s}-800.webp {w8}w, assets/img/{s}-1600.webp {w}w" sizes="{sizes}" width="{w}" height="{h}" alt="{e(al)}" {ld}decoding="async"{c}>'
def thumb(s):
    w,h=dims(s,800); return f'<img src="assets/img/{s}-800.webp" width="{w}" height="{h}" alt="{e(alt(s))}" loading="lazy" decoding="async">'
AR={a[0]:a for a in AREAS}; GR={g[0]:g for g in GROUPS}
def area_href(slug): return 'probate.html' if slug=='probate' else f'practice-areas.html#{slug}'
STATUS='<span class="status" data-status><i></i><span>Office hours Mon–Fri 8:30 AM – 5 PM ET</span></span>'
def stars(sz=''): return f'<span class="stars" role="img" aria-label="{RATING} out of 5 stars"><i></i><b style="--f:{float(RATING)/5*100:.0f}%"></b></span>'
def hl(t): return f'<span class="hl">{t}</span>'
def btn_call(cls='',label=None): return f'<a class="btn {cls}" href="{TEL}">{I["phone"]}<span class="lbl">{label or "Call "+PHONE}</span></a>'
def btn_consult(cls='ghost',label='Request a consultation'): return f'<a class="btn {cls}" href="contact.html#consult">{I["doc"]}<span class="lbl">{label}</span></a>'
NAV=[('why-hire-us.html','Why Hire Us'),('practice-areas.html','Practice Areas'),('probate.html','Probate Guide'),('team.html','Attorneys &amp; Staff'),('payments.html','Payments'),('contact.html','Contact')]
def header(cur):
    dd=''.join(f'<a href="{area_href(a[0])}"><span class="i">{I[a[3]]}</span>{e(a[1])}</a>' for a in AREAS)
    items=[]
    for f,t in NAV:
        ac=' aria-current="page"' if f==cur else ''
        if f=='practice-areas.html': items.append(f'<div class="dd"><a href="{f}"{ac}>{t}{I["down"]}</a><div class="ddm">{dd}<a class="all" href="practice-areas.html#finder">Not sure? Try the practice-area finder {I["arrow"]}</a></div></div>')
        else: items.append(f'<a href="{f}"{ac}>{t}</a>')
    msub=''.join(f'<a href="{area_href(a[0])}">{e(a[1])}</a>' for a in AREAS)
    mitems=f'<a href="index.html">Home</a><a href="why-hire-us.html">Why Hire Us</a><details><summary>Practice Areas {I["down"]}</summary><a href="practice-areas.html">All practice areas &amp; finder</a>{msub}</details>'+''.join(f'<a href="{f}">{t}</a>' for f,t in NAV[2:])+'<a href="faq.html">FAQ</a>'
    return f'''<a class="skip" href="#main">Skip to content</a><div class="progress" aria-hidden="true"></div>
<header class="hdr"><div class="wrap"><a class="brand" href="index.html" aria-label="{SHORT} home"><img src="assets/sermons-lockup-navy.svg" width="236" height="50" alt="{NAME}"></a>
<nav class="nav" aria-label="Main">{"".join(items)}</nav><div class="hdr-cta"><a class="icon-btn" href="{TEL}" aria-label="Call {PHONE}">{I["phone"]}</a><a class="btn sm" href="contact.html#consult">{I["doc"]}<span class="lbl">Consultation</span></a></div>
<button class="burger" type="button" aria-expanded="false" aria-controls="mnav" aria-label="Open menu"><span></span><span></span><span></span></button></div></header>
<nav class="mnav" id="mnav" aria-label="Mobile" aria-hidden="true">{mitems}<div class="ctas">{btn_call()}{btn_consult()}</div><p class="mstat">{STATUS}</p></nav>'''
def hours_table(): return '<table class="hours"><caption class="sr">Office hours (Eastern Time)</caption>'+''.join(f'<tr data-d="{n}"><th scope="row">{d}</th><td>{t}</td></tr>' for n,d,t in HOURS)+'</table>'
def social(): return '<div class="soc">'+''.join(f'<a href="{u}" target="_blank" rel="noopener">{I[k]}<span>{n}</span></a>' for k,n,u in SOCIAL)+f'<a href="{GMAPS}" target="_blank" rel="noopener">{I["google"]}<span>Google</span></a></div>'
def footer(egg=False):
    pages=''.join(f'<li><a href="{f}">{t}</a></li>' for f,t in [('index.html','Home')]+NAV+[('faq.html','FAQ')])
    ars=''.join(f'<li><a href="{area_href(a[0])}">{e(a[1])}</a></li>' for a in AREAS)
    eg='<p class="egg">P.S. Someone on the Attorneys &amp; Staff page nods when you tap him.</p>' if egg else ''
    return f'''<footer class="ftr"><div class="wrap"><div class="fgrid2">
<div class="fl"><img src="assets/sermons-lockup-white.svg" width="250" height="53" alt="{NAME}" loading="lazy"><p>A multi-practice law firm focusing on family law, probate and trusts, and general civil litigation. Main office in Orange Park, Florida.</p><div style="margin-top:16px">{social()}</div></div>
<div><h4>Explore</h4><ul>{pages}</ul></div>
<div><h4>Practice areas</h4><ul>{ars}</ul></div>
<div><h4>Visit or call</h4><ul><li><b style="color:#fff">Orange Park (main)</b><br>{ADDR1}<br>{CITY}, {REGION} {ZIP}</li><li><a href="{TEL}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Mon–Fri 8:30 AM – 5 PM ET</li><li>{STATUS}</li></ul></div>
</div><div class="legal"><p>{e(DISCLAIMER)}</p><p>Please don’t send confidential details through email or this website until you have spoken with the firm. Reviews are quoted exactly as written by clients; past client experiences do not guarantee a similar outcome.</p>{eg}<p>© 2026 {NAME}. Design preview by <a href="https://github.com/RGWebD">RGWebD</a>; content and photos from Sermons Law’s own website and Google listing. Official site: <a href="{SITE}">sermonsfirm.com</a>.</p></div></div></footer>
<div class="mbar">{btn_call("",'Call')}{btn_consult("ghost","Consultation")}</div>
<a class="pill" href="https://github.com/RGWebD" target="_blank" rel="noopener">Design preview by RGWebD</a>'''
def cta(bg='law-books',h='Let’s open your file.',p='Tell us what’s going on in a few sentences. The team will review it and get back to you about next steps.'):
    return f'''<section class="cta" aria-labelledby="cta-h"><div class="bg" aria-hidden="true">{pic(bg,"100vw",al="")}</div><div class="wrap"><div data-r><p class="kick">Request a consultation</p><h2 id="cta-h" class="split-h">{h}</h2><p>{p}</p><div class="btns">{btn_call("lt")}{btn_consult("lt ghost")}</div></div>
<div class="side" data-r style="--d:.15s"><p>{STATUS}</p><p>{I["pin"].replace("<svg","<svg style='width:16px;height:16px;vertical-align:-2px'")} {ADDR1}, {CITY}, {REGION} {ZIP}</p><p>Mon–Fri 8:30 AM – 5 PM ET · appointment required</p><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div></div></section>'''
def phero(kick,h1,sr,lead,photo,crumb,cap=None,extra=''):
    return f'''<section class="phero"><div class="wrap"><div><p class="crumbs"><a href="index.html">Home</a> / {crumb}</p><p class="kick">{kick}</p><h1 class="split-h">{h1}<span class="sr"> {sr}</span></h1><p class="lead">{lead}</p>{extra}</div>
<figure class="photo-card"><span class="tape" aria-hidden="true"></span>{pic(photo,"(max-width:980px) 80vw, 380px",eager=True)}<figcaption>{cap or ""}</figcaption></figure></div></section>'''
# ---------- structured data
def firm_ld():
    emp=[]
    for t in TEAM:
        p={'@type':'Person','name':t['name'],'jobTitle':t['role'],'worksFor':{'@id':BASE+'#firm'},'url':BASE+'team.html#'+t['slug']}
        if t['photo']: p['image']=BASE+f'assets/img/{t["photo"]}-800.webp'
        emp.append(p)
    rev=[{'@type':'Review','author':{'@type':'Person','name':n},'reviewBody':b,'reviewRating':{'@type':'Rating','ratingValue':5,'bestRating':5},'publisher':{'@type':'Organization','name':'Google'}} for n,s,b in REVIEWS if s=='G']
    return {'@context':'https://schema.org','@type':['LegalService','Attorney'],'@id':BASE+'#firm','name':NAME,'alternateName':SHORT,'slogan':TAGLINE,'description':ABOUT,
      'url':BASE,'logo':BASE+'assets/favicon-512.png','image':[BASE+'assets/og-image.jpg',BASE+'assets/img/sign-close-1600.webp'],'telephone':'+1-904-541-6492','email':EMAIL,
      'address':{'@type':'PostalAddress','streetAddress':ADDR1,'addressLocality':CITY,'addressRegion':REGION,'postalCode':ZIP,'addressCountry':'US'},
      'geo':{'@type':'GeoCoordinates','latitude':LAT,'longitude':LNG},'hasMap':GMAPS,
      'openingHoursSpecification':[{'@type':'OpeningHoursSpecification','dayOfWeek':['Monday','Tuesday','Wednesday','Thursday','Friday'],'opens':'08:30','closes':'17:00'}],
      'areaServed':[{'@type':'State','name':'Florida'}]+[{'@type':'City','name':c+', FL'} for c in CITIES],
      'knowsAbout':[a[1] for a in AREAS]+sorted({m for a in AREAS for m in a[4]}),
      'hasOfferCatalog':{'@type':'OfferCatalog','name':'Practice areas','itemListElement':[{'@type':'OfferCatalog','name':a[1],'url':BASE+area_href(a[0]),'itemListElement':[{'@type':'Offer','itemOffered':{'@type':'Service','name':m}} for m in a[4]]} for a in AREAS]},
      'aggregateRating':{'@type':'AggregateRating','ratingValue':RATING,'reviewCount':RCOUNT,'bestRating':5},'review':rev,
      'award':['2023 Best of Clay (Clay Today), Civil Attorney category, First Place Winner: Markus Sermons','2024 Best of Clay (Clay Today)'],
      'employee':emp,'founder':{'@type':'Person','name':'Markus A. Sermons'} if False else None,
      'department':[{'@type':'LegalService','name':NAME+' – San Marco Office','telephone':'+1-904-738-7207','address':{'@type':'PostalAddress','streetAddress':JAX_ADDR,'addressLocality':JAX_CITY,'addressRegion':REGION,'postalCode':JAX_ZIP,'addressCountry':'US'}}],
      'sameAs':[SITE]+[u for _,_,u in SOCIAL]+[GMAPS],
      'amenityFeature':[{'@type':'LocationFeatureSpecification','name':n,'value':True} for n in ['Wheelchair accessible','Online appointments','Gender-neutral restroom']]}
def clean(o):
    if isinstance(o,dict): return {k:clean(v) for k,v in o.items() if v is not None}
    if isinstance(o,list): return [clean(x) for x in o]
    return o
def bc_ld(items): return {'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'item':BASE+u} for i,(n,u) in enumerate([('Home','')]+items)]}
def faq_ld(qs): return {'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':re.sub('<[^>]+>','',a)}} for q,a in qs]}
def page(fname,title,desc,body,cur=None,ld=(),veil=False,egg=False):
    canon=BASE+('' if fname=='index.html' else fname)
    lds=''.join(f'<script type="application/ld+json">{json.dumps(clean(x),ensure_ascii=False)}</script>' for x in [firm_ld()]+list(ld))
    v=''
    if veil: v=f'<div class="veil" role="dialog" aria-label="Intro"><div class="vin"><img class="shield" src="assets/sermons-icon-white.svg" width="74" height="74" alt=""><div class="sig">{SIG}</div><p class="vt">{TAGLINE}</p></div><button class="skipi" type="button">Skip intro</button></div>'
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{canon}"><meta name="robots" content="index,follow"><meta name="theme-color" content="#2D2D72">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{BASE}assets/og-image.jpg"><meta property="og:site_name" content="{NAME}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="assets/favicon-32.png"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preload" href="assets/fonts/newsreader.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="assets/fonts/hanken.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/styles.css">{lds}</head><body>{v}{header(cur)}<main id="main">{body}</main>{footer(egg)}<script src="assets/script.js" defer></script></body></html>'''
# ---------- components
def marquee():
    items=''.join(f'<a href="{area_href(a[0])}">{I[a[3]]}{e(a[1])}</a>' for a in AREAS)
    return f'<div class="marq" aria-label="Practice areas"><div class="tr">{items}<span class="dupe" aria-hidden="true">{items.replace("<a ","<a tabindex=\"-1\" ")}</span></div></div>'
def finder(h='What’s going on?',sub='Pick the situation closest to yours. We’ll point you to the right practice area and pre-fill the consultation form.'):
    chips=''.join(f'<button type="button" aria-pressed="false" data-i="{i}">{e(s)}</button>' for i,(s,a,t) in enumerate(FINDER))
    return f'''<div class="finder" id="finder"><div data-r><p class="kick">Practice-area finder</p><h2 class="split-h">{h}<span class="sr"> Find the right practice area at Sermons Law</span></h2><p class="lead">{sub}</p><div class="chips" role="group" aria-label="Situations">{chips}</div></div>
<div class="fres" aria-live="polite" data-r style="--d:.1s"><span class="ico">{I["folder"]}</span><div class="empty"><span class="note">Your file starts here.</span><p>Choose a situation on the left. You’ll see the matching practice area, the kinds of matters the firm lists for it, and a one-tap way to ask about it.</p><p class="small">Areas of focus: {", ".join(a[1] for a in AREAS)}.</p></div></div></div>'''
def finder_data():
    blurb={'probate':'They guide families through Florida probate, from the Petition for Administration to closing the estate.','estate-planning':'Estate planning that makes things easier for your loved ones, including plans that can avoid probate when appropriate.',
      'guardianship':'Guardianship matters, including guardianship disputes, for families looking after a loved one.','litigation':'Civil litigation and dispute resolution, including will contests and trust disputes.',
      'injury':'When you’re injured in an accident and your rights need to be protected.','divorce':'Divorce and family matters, handled with the focus kept on what matters most to your family.',
      'custody':'Adoption, custody and parenting plans, with the best interests of the children first.','support':'Child support and alimony, including Department of Revenue child support cases.'}
    gname={g[0]:g[1] for g in GROUPS}
    d={'arrow':I['arrow'],'docicon':I['doc'],'sit':[{'s':s,'a':a,'t':t} for s,a,t in FINDER],'areas':{a[0]:{'name':a[1],'group':gname[a[2]],'icon':I[a[3]],'m':a[4][:7],'blurb':blurb[a[0]],'href':area_href(a[0])} for a in AREAS}}
    return '<script type="application/json" id="finder-data">'+json.dumps(d,ensure_ascii=False).replace('</','<\\/')+'</script>'
def rcard(r,i=0,cls=''):
    n,s,b=r; rot=[-1.2,.9,-.5,1.3,-.9,.6][i%6]
    src={'G':'Google review','T':'Google review (shown on their website)','S':'Testimonial on their website'}[s]
    lg=' long' if len(b)>420 else ''
    st=stars() if s=='G' else ''
    body=e(b).replace('\n','<br>')
    return f'<figure class="icard{lg} {cls}" style="--rot:{rot}deg" data-r><blockquote>“{body}”</blockquote><footer><span>{e(n)}</span>{st}</footer><span class="src">{I["google"] if s!="S" else I["doc"]}{src}</span></figure>'
def tcard(t,link=True,tag='a'):
    ph=f'<div class="ph">{pic(t["photo"],"(max-width:640px) 90vw, (max-width:980px) 45vw, 360px",al=t["name"]+", "+t["role"])}</div>' if t['photo'] else f'<div class="ph"><div class="noph"><div><span>{"".join(w[0] for w in t["short"].split()[:2])}</span><small>Photo not on their website yet</small></div></div></div>'
    inner=f'<span class="tab">{e(t["role"])}</span><div class="tin">{ph}<h3>{e(t["name"])}</h3><p class="role">{e(t["role"])}</p></div>'
    return f'<a class="tcard" href="team.html#{t["slug"]}" data-r>{inner}</a>' if link else f'<div class="tcard">{inner}</div>'
def record():
    return f'''<div class="record">
<div class="rec" data-r><span class="stampy">ON FILE</span><span class="num" data-count data-v="{MATTERS}">{MATTERS}</span><span class="lbl">Matters handled</span><small>As stated on their website</small></div>
<div class="rec" data-r style="--d:.08s"><span class="stampy">VERIFIED</span><span class="num" data-count data-v="{RATING}" data-dec="1">{RATING}</span><span class="lbl">Google rating {stars()}</span><small>From the Google Business Profile</small></div>
<div class="rec" data-r style="--d:.16s"><span class="stampy">ON FILE</span><span class="num" data-count data-v="{RCOUNT}">{RCOUNT}</span><span class="lbl">Google reviews</span><small>As of November 2026</small></div>
<div class="rec" data-r style="--d:.24s"><span class="stampy">AWARDED</span><div class="badges">{thumb("badge-2023")}{thumb("badge-2024")}</div><span class="lbl">Best of Clay 2023 &amp; 2024</span><small>Clay Today readers’ awards</small></div></div>'''
def memo(photo='team-office',cap='The Orange Park team'):
    return f'''<div class="memo-wrap"><article class="memo" data-r><div class="mh"><span>Memorandum</span><img src="assets/sermons-icon.svg" width="54" height="54" alt="" loading="lazy"></div>
<dl><dt>To</dt><dd>You, and the people who matter most to you</dd><dt>From</dt><dd>{NAME}</dd><dt>Re</dt><dd>{WHY_H}</dd></dl>
<h2 class="sr">{WHY_H}: why clients choose Sermons Law</h2><p>{e(WHY)}</p><p>{e(WHY_END)}</p>
<div class="sign"><div class="sg sigdraw">{SIG}</div><small>From the Why Choose Us section of sermonsfirm.com</small></div></article>
<figure class="photo-card" data-r style="--d:.15s"><span class="tape" aria-hidden="true"></span>{pic(photo,"(max-width:980px) 80vw, 400px")}<figcaption>{cap}</figcaption></figure></div>'''
def guide(full=True):
    T=['Who can open the case','The petition','Formal or summary?','Who serves as personal representative','Creditor deadlines','Closing the estate']
    tabs=''.join(f'<button type="button" role="tab" id="gt{i}" aria-controls="gp{i}" aria-selected="{str(i==0).lower()}" tabindex="{0 if i==0 else -1}"><b>{i+1}</b><span>{t}</span></button>' for i,t in enumerate(T))
    nav=lambda i: f'<div class="gnav"><button type="button" class="gprev">{I["left"]}Previous</button><button type="button" class="gnext">Next: {T[i+1] if i+1<len(T) else ""}{I["arrow"]}</button></div>'
    chk=lambda xs: '<ul class="checks">'+''.join(f'<li>{I["check"]}<span>{e(x)}</span></li>' for x in xs)+'</ul>'
    P=[]
    P.append(f'<h3>Who can open a probate case?</h3><p>In Florida, any interested party can file to open a probate case. This includes:</p>{chk(OPENERS)}<p>Any of these individuals may serve as the petitioner who initiates the case.</p>')
    P.append(f'''<h3>It starts with a petition.</h3><p>A probate case officially begins when a <b>Petition for Administration</b> is filed with the court.</p>
<div style="display:flex;gap:18px;align-items:center;flex-wrap:wrap;margin:10px 0 6px"><div style="background:#fff;border:1px solid var(--line);box-shadow:var(--sh);padding:18px 20px;border-radius:4px;width:230px;position:relative;transform:rotate(-2deg)" aria-hidden="true"><div style="font:700 .62rem/1.3 var(--sans);letter-spacing:.16em;color:var(--mute)">IN THE CIRCUIT COURT</div><div style="font:600 1.15rem/1.2 var(--serif);color:var(--navy);margin:8px 0 10px">Petition for Administration</div><div style="height:6px;background:var(--paper2);border-radius:3px;margin:6px 0"></div><div style="height:6px;background:var(--paper2);border-radius:3px;margin:6px 0;width:80%"></div><div style="height:6px;background:var(--paper2);border-radius:3px;margin:6px 0;width:60%"></div><span class="stamp" style="position:absolute;right:-16px;bottom:-14px">Filed</span></div>
<p class="note" style="max-width:260px">Illustration only. Your petition depends on the estate.</p></div>''')
    yn=lambda q,t: f'<div class="q"><span>{t}</span><div class="yn" data-q="{q}" role="group" aria-label="{e(t)}"><button type="button" data-v="y" aria-pressed="false">Yes</button><button type="button" data-v="n" aria-pressed="false">No</button></div></div>'
    P.append(f'''<h3>Formal or summary administration?</h3><p>Florida recognizes two primary forms of probate. Answer three questions to see which general rule applies.</p>
<div class="quiz">{yn("v","Is the estate worth more than $75,000?")}{yn("p","Must a personal representative be appointed?")}{yn("t","Has the person been deceased for more than two years?")}</div>
<div class="verdict" aria-live="polite"><b>Answer the questions above</b>Your answers update this note. It reflects the general rules on the firm’s probate page, not advice about your situation.</div>
<p class="small mute" style="margin-top:14px"><b>Formal administration</b> is the most common type of probate. <b>Summary administration</b> is faster and less expensive, but it is not appropriate for every situation.</p>''')
    P.append(f'''<h3>Who serves as personal representative?</h3><p>Understanding whether the decedent had a will determines who has priority to serve as personal representative.</p>
<div class="toggle" role="group" aria-label="Was there a will?"><button type="button" data-will="t" aria-pressed="true">There is a will (testate)</button><button type="button" data-will="i" aria-pressed="false">No will (intestate)</button></div>
<div data-will="t"><div class="who"><span class="p">{I["doc"]}The person named in the will</span></div><p>The person named in the will has first priority to serve as personal representative.</p></div>
<div data-will="i" hidden><div class="who"><span class="p">{I["hands"]}Spouse</span><span class="ar">{I["arrow"]}</span><span class="p">{I["kids"]}Children</span></div><p>Priority goes first to the spouse, then to the children. If there are multiple children, the majority may select who will serve.</p></div>''')
    P.append(f'''<h3>Creditor deadlines and claims</h3><p>Creditors generally have two years from the date of death to file a claim. However, this period can be shortened. Tap each deadline:</p>
<div class="tline"><div class="bar" aria-hidden="true"><i></i></div><div class="marks">
<button type="button" class="mk" data-w="4" aria-pressed="false" data-t="If a creditor is served with a Notice to Creditors, they have 30 days to file a claim."><b>30 days</b>After a Notice to Creditors is served</button>
<button type="button" class="mk" data-w="12" aria-pressed="false" data-t="Creditors who cannot be located must be notified by publication, which triggers a 90-day claim period from the first publication date."><b>90 days</b>From the first publication date</button>
<button type="button" class="mk" data-w="100" aria-pressed="true" data-t="Creditors generally have two years from the date of death to file a claim."><b>2 years</b>From the date of death (general rule)</button></div>
<p class="tl-t" aria-live="polite" style="margin-top:16px;font-weight:600">Creditors generally have two years from the date of death to file a claim.</p></div>''')
    months=''.join(f'<i class="{"on" if 4<=m<=8 else ""}"><span>{m}</span></i>' for m in range(1,13))
    P.append(f'''<h3>Closing the estate</h3><p>Probate has two primary goals:</p>{chk(PROBATE_GOALS)}
<p>On average, probate in Florida lasts <b>four to eight months</b>, though more complex cases can take longer.</p><div class="months" role="img" aria-label="Months 4 through 8 highlighted on a 12-month scale">{months}</div><p style="margin-top:34px">Once all creditor deadlines have passed and the estate’s business is complete, the estate can move toward closing and distributing any remaining assets.</p>
<div class="btns" style="margin-top:20px"><a class="btn sm" href="contact.html?topic=Probate#consult">{I["doc"]}<span>Ask about a probate case</span></a>{btn_call("sm ghost")}</div>''')
    panes=''.join(f'<div class="gpane" role="tabpanel" id="gp{i}" aria-labelledby="gt{i}"{"" if i==0 else " hidden"}><span class="eno">Docket entry {i+1} of {len(T)}</span>{p}{nav(i)}</div>' for i,p in enumerate(P))
    fine=f'<p class="gfine">{I["info"]}<span>General information drawn from the firm’s Probate and Estate Administration page. It is not legal advice, and every estate is different. Talk with an attorney about your situation.</span></p>'
    return f'<div class="guide" data-r><div class="gtabs" role="tablist" aria-label="Probate steps"><span class="gt">What happens in probate</span>{tabs}</div><div class="gpanes">{panes}{fine}</div></div>'
PAGES=[]
def add(fname,title,desc,body,**k): PAGES.append((fname,title,desc,body,k))
# ---------- HOME
def home():
    sheets=[('office-desk','Office','The nameplate','Orange Park office'),('sign-close','Sign','Find us here','1543 Kingsley Ave'),('award-plaque','Award','Best of Clay 2023','Civil Attorney · 1st place')]
    tabs=''.join(f'<button type="button" aria-selected="{str(i==0).lower()}" aria-label="Show photo: {e(c)}">{t}</button>' for i,(s,t,c,sm) in enumerate(sheets))
    sh=''.join(f'<figure class="sheet{" on" if i==0 else ""}">{pic(s,"(max-width:980px) 86vw, 520px",eager=(i==0))}<figcaption>{c}<small>{sm}</small></figcaption></figure>' for i,(s,t,c,sm) in enumerate(sheets))
    clip='<svg class="clip" viewBox="0 0 30 80" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" aria-hidden="true"><path d="M10 22V62a8 8 0 0 0 16 0V14a11 11 0 0 0-22 0v50a14 14 0 0 0 28 0V24"/></svg>'
    hero=f'''<section class="hero"><div class="hero-bg" aria-hidden="true"></div><div class="wrap"><div>
<p class="kick">Orange Park · Jacksonville · All of Florida</p>
<h1 class="split-h">Your case, in {hl("plain terms.")}<span class="sr"> Sermons Law, PLLC: probate, estate planning, family law and civil litigation attorneys in Orange Park, Florida</span></h1>
<p class="lead">{e(HERO_LINE)} Sermons Law is a multi-practice firm focusing on family law, probate and trusts, and general civil litigation, with a team that explains every step.</p>
<div class="btns">{btn_call()}{btn_consult()}</div>
<div class="docket"><span class="lb">Docket status</span><a class="rt" href="{GMAPS}" target="_blank" rel="noopener">{I["google"]}{RATING} {stars()} <span class="mute" style="font-weight:600">{RCOUNT} reviews</span></a>{STATUS}</div></div>
<div class="folder" aria-label="Case file of photos from Sermons Law"><div class="back"></div><div class="tabs" role="group" aria-label="Photo tabs">{tabs}</div>{sh}{clip}
<div class="label">Client file<b>{NAME}</b></div><div class="stamp">Main office<br><b>Orange Park</b></div></div></div></section>'''
    if False: pass
    areas=''.join(f'<a class="acard" href="{area_href(a[0])}" data-r style="--d:{(i%4)*.06:.2f}s"><span class="ai">{I[a[3]]}</span><h3>{e(a[1])}</h3><ul>{"".join(f"<li>{e(m)}</li>" for m in a[4][:3])}</ul><span class="tlink">Learn more {I["arrow"]}</span></a>' for i,a in enumerate(AREAS))
    revs=[r for r in REVIEWS if r[0] in ('Callie W.','Michelle N.','James S.')]
    att=[t for t in TEAM if t['role']=='Attorney' and t['photo']]
    body=hero+marquee()+f'''
<section class="sec" id="finder-sec"><div class="wrap">{finder()}</div></section>
<section class="sec ruled"><div class="wrap">{memo()}</div></section>
<section class="sec tight"><div class="wrap"><div class="head c"><p class="kick">By the record</p><h2 class="split-h">The numbers on file.<span class="sr"> Sermons Law reviews, rating and awards</span></h2></div>{record()}</div></section>
<section class="sec alt"><div class="wrap"><div class="teaser"><div data-r><p class="kick">Signature guide</p><h2 class="split-h">What happens in {hl("probate?")}<span class="sr"> Florida probate explained step by step</span></h2><p class="lead">{e(PROBATE_INTRO.split(". ")[0])}. Walk through it in six short docket entries, with a quick formal-or-summary check and the creditor deadlines.</p><a class="btn" href="probate.html">{I["scroll"]}<span>Open the probate guide</span></a></div>
<ol class="tsteps" data-r style="--d:.1s">{"".join(f'<li><b>{i+1}</b><span>{t}</span></li>' for i,t in enumerate(['Who can open the case','The petition','Formal or summary?','Who serves as personal representative','Creditor deadlines','Closing the estate']))}</ol></div></div></section>
<section class="sec"><div class="wrap"><div class="head"><p class="kick">In clients’ words</p><h2 class="split-h">Notes from the file.<span class="sr"> Client reviews of Sermons Law</span></h2><p class="lead">{RATING} stars from {RCOUNT} Google reviews. Quoted exactly as written.</p></div><div class="cards">{"".join(rcard(r,i) for i,r in enumerate(revs))}</div><p style="margin-top:34px"><a class="tlink" href="why-hire-us.html#reviews">Read more reviews {I["arrow"]}</a></p></div></section>
<section class="sec alt"><div class="wrap"><div class="head"><p class="kick">Attorneys</p><h2 class="split-h">The people on your case.<span class="sr"> Sermons Law attorneys</span></h2><p class="lead">{e(TEAM_INTRO.split(". ")[0])}.</p></div><div class="team">{"".join(tcard(t) for t in att)}</div><p style="margin-top:30px"><a class="tlink" href="team.html">Meet the full team {I["arrow"]}</a></p></div></section>
{cta()}'''+finder_data()
    add('index.html',f'{NAME} | Probate, Family Law & Civil Litigation Attorneys in Orange Park, FL',f'Orange Park, FL law firm for probate, wills and trusts, guardianship, divorce and family law, and civil litigation. {RATING} stars from {RCOUNT} Google reviews. Call {PHONE}.',body,veil=True)
home()
def lbtn(s,cap,rot=0):
    return f'<button type="button" class="gi" style="--rot:{rot}deg" data-full="assets/img/{s}-1600.webp" data-cap="{e(cap)}" data-alt="{e(alt(s))}" aria-label="Open photo: {e(cap)}">{thumb(s)}<span class="cap">{e(cap)}</span></button>'
LIGHTBOX=f'<div class="tlb" aria-hidden="true" role="dialog" aria-label="Photo viewer"><button class="x" type="button" aria-label="Close photo">{I["x"]}</button><figure><img alt=""><figcaption></figcaption></figure></div>'
# ---------- WHY HIRE US
def why():
    aw=''.join(f'<div class="aw" data-r style="--d:{i*.1}s">{thumb(s)}<div><h3>{t}</h3><p>{d}</p></div></div>' for i,(s,t,d) in enumerate(AWARDS))
    strip=''.join(lbtn(s,c,r) for s,c,r in [('office-desk','On the desk',-1.5),('sign-close','Out front',1.2),('bobblehead','On the bookshelf',-.8)])
    body=phero('Why hire us',f'Our people make the {hl("difference.")}','Why clients choose Sermons Law, PLLC in Orange Park, FL',e(WHY.split('. ')[0])+'. '+'Here’s how the firm describes its approach, what clients say, and the recognition on the wall.','sign-wide','Why Hire Us','Kingsley Ave, Orange Park')+f'''
<section class="sec ruled"><div class="wrap">{memo('team-office','Part of the team, in the office')}</div></section>
<section class="sec"><div class="wrap awards"><figure class="photo-card" data-r><span class="tape" aria-hidden="true"></span>{pic("award-plaque","(max-width:980px) 80vw, 460px")}<figcaption>Best of Clay 2023 · Civil Attorney</figcaption></figure>
<div><p class="kick">Recognition</p><h2 class="split-h">On the wall.<span class="sr"> Sermons Law awards: Clay Today Best of Clay</span></h2><p class="lead">Clay Today’s Best of Clay awards, as shown on the firm’s Google listing. The 2023 plaque reads: “2023 Best of Clay · Clay Today · Civil Attorney Category · Markus Sermons · First Place Winner.”</p><div class="awlist">{aw}</div></div></div></section>
<section class="sec alt tight"><div class="wrap memo-wrap"><div data-r><p class="kick">In the community</p><h2 class="split-h">Proud sponsor of OPHS Football.<span class="sr"> Sermons Law community sponsorship in Orange Park</span></h2><p class="lead">The firm’s banner, photographed and shared on their Google listing: “Proud sponsor of OPHS Football · Sermons Law, PLLC · Passion and Dependability.”</p></div><figure class="photo-card wide" data-r style="--d:.1s"><span class="tape" aria-hidden="true"></span>{pic("sponsor","(max-width:980px) 86vw, 440px")}<figcaption>Friday nights</figcaption></figure></div></section>
<section class="sec"><div class="wrap"><div class="head"><p class="kick">Around the office</p><h2 class="split-h">A look inside the file.<span class="sr"> Photos of the Sermons Law office</span></h2></div><div class="strip">{strip}</div></div></section>
<section class="sec alt" id="reviews"><div class="wrap"><div class="head"><p class="kick">Client reviews</p><h2 class="split-h">{RATING} stars, {RCOUNT} reviews.<span class="sr"> Sermons Law Google reviews</span></h2><p class="lead">A selection of client reviews, quoted exactly as written (including the occasional typo). <a href="{GMAPS}" target="_blank" rel="noopener">Read every review on Google</a>.</p></div><div class="masonry">{"".join(rcard(r,i) for i,r in enumerate(REVIEWS))}</div></div></section>
{cta("law-books")}{LIGHTBOX}'''
    add('why-hire-us.html',f'Why Hire Us | {NAME}, Orange Park FL',f'Why clients choose Sermons Law: a team that makes the legal process make sense. {RATING} stars from {RCOUNT} Google reviews and Clay Today Best of Clay 2023 and 2024.',body,cur='why-hire-us.html',ld=[bc_ld([('Why Hire Us','why-hire-us.html')])])
why()
# ---------- PRACTICE AREAS
def practice():
    cards=''.join(f'<a class="acard" href="{area_href(a[0])}" data-r style="--d:{(i%4)*.06:.2f}s"><span class="ai">{I[a[3]]}</span><h3>{e(a[1])}</h3><ul>{"".join(f"<li>{e(m)}</li>" for m in a[4][:3])}</ul><span class="tlink">{"Probate guide" if a[0]=="probate" else "Details"} {I["arrow"]}</span></a>' for i,a in enumerate(AREAS))
    secs=''
    for gk,gn,_ in GROUPS:
        ars=[a for a in AREAS if a[2]==gk]
        sub=''.join(f'<div id="{a[0]}" style="margin-bottom:26px;scroll-margin-top:110px"><h3 style="display:flex;gap:10px;align-items:center"><span class="ai" style="width:34px;height:34px;color:var(--blue);display:inline-grid">{I[a[3]]}</span>{e(a[1])}</h3><ul class="mlist" aria-label="{e(a[1])} matters">{"".join(f"<li>{e(m)}</li>" for m in a[4])}</ul>{"<p style=\'margin-top:12px\'><a class=\'tlink\' href=\'probate.html\'>Step-by-step probate guide "+I["arrow"]+"</a></p>" if a[0]=="probate" else ""}</div>' for a in ars)
        paras=''.join(f'<p>{e(p)}</p>' for p in GROUPS_DISPLAY[gk])
        topic={'estates':'Probate','family':'Family Law','civil':'Civil Dispute'}[gk]
        secs+=f'<section class="grp-sec" id="g-{gk}"><div data-r><p class="kick">Practice group</p><h2>{e(gn)}</h2>{paras}<a class="btn sm" href="contact.html?topic={topic.replace(" ","%20")}#consult">{I["doc"]}<span>Ask about {e(gn.split(",")[0].lower())}</span></a></div><div data-r style="--d:.1s">{sub}</div></section>'
    body=phero('Practice areas',f'Eight areas of {hl("focus.")}','Practice areas at Sermons Law, PLLC: probate, estate planning, guardianship, divorce, custody, child support, injury and civil litigation',e(ABOUT.split(' to protect')[0])+'.','law-books','Practice Areas','Florida Jurisprudence, on the shelf')+f'''
<section class="sec tight"><div class="wrap">{finder()}</div></section>
<section class="sec alt"><div class="wrap"><div class="head"><p class="kick">Areas of focus</p><h2 class="split-h">Every tab in the cabinet.<span class="sr"> All Sermons Law practice areas</span></h2><p class="lead">{e(ABOUT2)}</p></div><div class="areas">{cards}</div></div></section>
<section class="sec"><div class="wrap">{secs}<p class="small mute" style="margin-top:20px">Matter lists are from the firm’s own practice-areas page. Listing a matter type is not a promise of any result.</p></div></section>
{cta("sign-wide")}'''+finder_data()
    add('practice-areas.html',f'Practice Areas | Probate, Family Law, Injury & Litigation | {SHORT}','Probate, wills and trusts, guardianship and elder law, litigation, accidents and injury, divorce, adoption and custody, child support and alimony. Find the right practice area in seconds.',body,cur='practice-areas.html',ld=[bc_ld([('Practice Areas','practice-areas.html')])])
practice()
# ---------- PROBATE
def probate():
    body=phero('Probate and estate administration',f'What happens in {hl("probate,")} step by step.','A plain-language guide to Florida probate from Sermons Law, PLLC',e(PROBATE_INTRO),'office-desk','<a href="practice-areas.html">Practice Areas</a> / Probate','Orange Park office')+f'''
<section class="sec tight" style="padding-top:10px"><div class="wrap">{guide()}</div></section>
<section class="sec ruled"><div class="narrow"><p class="kick">Summary</p><h2 class="split-h">The short version.<span class="sr"> Summary of the Florida probate process</span></h2><p class="lead">{e(PROBATE_SUMMARY)}</p>
<p>Sermons Law’s probate practice spans throughout the State of Florida. Their team includes paralegal Maria A. Stewart, who “has a passion for helping clients navigate through the probate process.”</p><div class="btns" style="margin-top:20px"><a class="btn" href="contact.html?topic=Probate#consult">{I["doc"]}<span>Ask about a probate case</span></a><a class="btn ghost" href="practice-areas.html#estate-planning">{I["pen"]}<span>Planning ahead instead?</span></a></div></div></section>
{cta("law-books","Lost someone? Let’s take the next step together.","Share a few details about the estate and your role in it. The team will explain the options in plain terms.")}'''
    add('probate.html',f'Florida Probate, Step by Step | Probate Attorneys in Orange Park | {SHORT}','How Florida probate works: who can open a case, the Petition for Administration, formal vs. summary administration ($75,000 and two-year rules), personal representatives, creditor deadlines and closing.',body,cur='probate.html',ld=[bc_ld([('Practice Areas','practice-areas.html'),('Probate','probate.html')])])
probate()
# ---------- TEAM
def team():
    roster=''.join(f'<a href="#{t["slug"]}"><b>{e(t["short"])}</b><span>{e(t["role"])}</span></a>' for t in TEAM)
    also=''.join(f'<div id="{t["slug"]}" style="scroll-margin-top:110px">{tcard(t,link=False)}</div>' for t in TEAM if not t['bio'])
    bios=''
    for t in TEAM:
        if not t['bio']:
            continue
        fo=f'<ul class="focus" aria-label="Focus areas">{"".join(f"<li>{e(x)}</li>" for x in t["focus"])}</ul>' if t['focus'] else ''
        bios+=f'<article class="bio" id="{t["slug"]}">{tcard(t,link=False)}<div data-r><p class="kick">{e(t["role"])}</p><h2>{e(t["name"])}</h2>{fo}{"".join(f"<p>{e(p)}</p>" for p in t["bio"])}</div></article>'
    nob=[t for t in TEAM if not t['bio']]
    nobs=''.join(f'<span id="{t["slug"]}" style="display:inline-block;scroll-margin-top:110px"><b>{e(t["name"])}</b>, {e(t["role"])}</span>' for t in nob)
    body=phero('Attorneys and staff',f'A village behind {hl("every file.")}','Meet the attorneys and staff of Sermons Law, PLLC',e(TEAM_INTRO),'team-office','Attorneys &amp; Staff','In the office')+f'''
<section class="sec tight" style="padding-bottom:10px"><div class="wrap"><nav class="roster" aria-label="Team roster">{roster}</nav></div></section>
<section class="sec" style="padding-top:20px"><div class="wrap">{bios}<div style="border-top:1px solid var(--line);padding-top:40px"><p class="kick">Also on the team</p><div class="team">{also}</div></div></div></section>
<section class="sec alt tight"><div class="wrap memo-wrap"><div data-r><p class="kick">One more team member</p><h2>The bookshelf bobblehead.</h2><p class="lead">Spotted in the office and shared on the firm’s Google listing. Go ahead, give him a tap.</p></div><figure class="photo-card" style="transform:rotate(-2deg)" data-r><span class="tape" aria-hidden="true"></span><div class="bob" role="button" tabindex="0" aria-label="Tap to make the bobblehead nod">{pic("bobblehead","(max-width:980px) 86vw, 440px").replace('class="','class="').replace("<img ","<img style='aspect-ratio:16/9;object-fit:cover' ")}</div><figcaption>Nods in agreement</figcaption></figure></div></section>
{cta("sign-close")}'''
    add('team.html',f'Attorneys & Staff | {NAME}','Meet attorneys Markus A. Sermons, Kyle J. Marcil, Jahlysa S. Jenkins and Sarah M. Moses, and the paralegals and staff of Sermons Law, PLLC in Orange Park, FL.',body,cur='team.html',ld=[bc_ld([('Attorneys & Staff','team.html')])])
team()
# ---------- PAYMENTS
def payments():
    cards=''.join(f'<div class="pcard{" rec2" if i==1 else ""}" data-r style="--d:{i*.1}s"><span class="ai">{I["card"] if i==0 else I["shield"]}</span><h2 style="font-size:1.8rem">{t}</h2><p>{e(d)}</p><a class="btn" href="{u}" target="_blank" rel="noopener">{I["arrow"]}<span>{t}</span></a></div>' for i,(t,u,d) in enumerate(PAY))
    body=phero('Payments',f'Pay an invoice or {hl("retainer.")}','Make a payment to Sermons Law, PLLC',e(PAY_INTRO),'sign-wide','Payments','Kingsley Ave, Orange Park')+f'''
<section class="sec tight"><div class="wrap"><div class="pay">{cards}</div><p class="small mute" style="margin-top:26px">Both buttons open the firm’s secure payment links (hosted by Clio) in a new tab. Questions about a bill? Call <a href="{TEL}">{PHONE}</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div></section>
{cta("law-books")}'''
    add('payments.html',f'Payments | {NAME}','Pay a Sermons Law invoice or retainer online through the firm’s secure payment links.',body,cur='payments.html',ld=[bc_ld([('Payments','payments.html')])])
payments()
# ---------- FAQ
FAQS=[(q,a,'From the firm’s FAQ') for q,a in SITE_FAQ]+[
 ('Where is the office?',f'The main office is at {ADDR1}, {CITY}, {REGION} {ZIP}. The firm’s website also lists a San Marco office at {JAX_ADDR}, {JAX_CITY}, {REGION} {JAX_ZIP}.','Contact page'),
 ('What are your hours? Do I need an appointment?','Monday through Friday, 8:30 AM to 5 PM Eastern; closed Saturday and Sunday. Appointments are required, and online appointments are available.','Google listing'),
 ('What areas do you serve?','Clients throughout Jacksonville, Orange Park, St. Augustine, Green Cove Springs, Yulee, and surrounding areas. Their injury and probate practices span throughout the State of Florida.','Home page'),
 ('What kinds of cases do you handle?','Probate; Wills, Trusts, and Estate Planning; Litigation and Dispute Resolution; Accidents and Injury; Divorce and Family; Adoption and Child Custody; Child Support and Alimony; and Guardianship and Elder Law. <a href="practice-areas.html">See every practice area</a>.','Home page'),
 ('How long does probate take in Florida?','On average, probate in Florida lasts four to eight months, though more complex cases can take longer. <a href="probate.html">Walk through the probate guide</a>.','Probate page'),
 ('How do I pay my bill?','Use the <a href="payments.html">Payments page</a>: “Pay Invoice” for a bill you have received, or “Pay Retainer” for money toward future fees and expenses. If you are unsure, the firm says Pay Retainer is the best choice.','Payments page'),
 ('Is the office wheelchair accessible?','The Google listing marks the office as wheelchair accessible and notes a gender-neutral restroom.','Google listing'),
 ('Does contacting the firm make me a client?','No. Contacting the firm, including through this website, does not create an attorney-client relationship. Please don’t send confidential information until you have spoken with the firm.','Standard notice')]
def faqp():
    items=''.join(f'<details data-r><summary>{e(q)}{I["plus"]}</summary><div><p>{a}</p><p class="src">Source: {s}</p></div></details>' for q,a,s in FAQS)
    body=phero('FAQ',f'Questions, {hl("answered.")}','Frequently asked questions about Sermons Law, PLLC','Straight answers about timelines, fees, the office and payments, from the firm’s own website and Google listing.','law-books','FAQ','From the shelf')+f'''
<section class="sec tight"><div class="narrow faq">{items}</div></section>{cta("sign-close")}'''
    add('faq.html',f'FAQ | {NAME}','How long cases take, fees, office hours and appointments, service area, probate timelines, payments and accessibility at Sermons Law in Orange Park, FL.',body,cur='faq.html',ld=[bc_ld([('FAQ','faq.html')]),faq_ld([(q,a) for q,a,s in FAQS])])
faqp()
# ---------- CONTACT
def contact():
    opts=''.join(f'<option>{e(t)}</option>' for t in TOPICS)
    form=f'''<form class="form" id="consult-form" novalidate><span class="tape" aria-hidden="true" style="left:30%"></span><p class="kick">Consultation request</p><h2 id="consult">Start your file.</h2><p class="mute">Fill this in and tap <b>Send</b>: your email app opens with a ready-to-send message to {EMAIL}. Nothing is sent until you press send there.</p>
<div class="fgrid"><label>First name<input name="first" id="f-first" autocomplete="given-name" required></label><label>Last name<input name="last" id="f-last" autocomplete="family-name" required></label>
<label>Email<input type="email" name="email" id="f-email" autocomplete="email" required></label><label>Phone<input type="tel" name="phone" id="f-phone" autocomplete="tel" inputmode="tel" required></label>
<label class="full">Topic that best describes your legal issue<select name="topic" id="f-topic" required><option value="">Choose a topic</option>{opts}</select></label>
<label class="full">Brief description of what you are trying to accomplish or get help with<textarea name="desc" id="f-desc" required placeholder="A few sentences is plenty. Please leave out confidential details for now."></textarea></label></div>
<p class="err" hidden></p><div class="btns"><button class="btn" type="submit">{I["mail"]}<span>Send by email</span></button>{btn_call("ghost")}</div>
<p class="fine">{I["info"]}<span>Contacting the firm does not create an attorney-client relationship. Please don’t include confidential information until you have spoken with the firm.</span></p></form>'''
    side=f'''<div><div class="office" data-r><h3>Orange Park <small>Main office</small></h3><p class="line-i">{I["pin"]}<span>{ADDR1}<br>{CITY}, {REGION} {ZIP}</span></p><p class="line-i">{I["phone"]}<a href="{TEL}">{PHONE}</a></p><p class="line-i">{I["mail"]}<a href="mailto:{EMAIL}">{EMAIL}</a></p><p style="margin-top:10px"><a class="tlink" href="{GMAPS}" target="_blank" rel="noopener">Directions on Google Maps {I["arrow"]}</a></p></div>
<div class="office" data-r style="--d:.08s"><h3>San Marco <small>Jacksonville office</small></h3><p class="line-i">{I["pin"]}<span>{JAX_ADDR}<br>{JAX_CITY}, {REGION} {JAX_ZIP}</span></p><p class="line-i">{I["phone"]}<a href="{TEL2}">{PHONE2}</a></p></div>
<div class="office" data-r style="--d:.16s"><h3>Hours <small>Eastern Time</small></h3><p>{STATUS}</p>{hours_table()}<p class="small mute" style="margin-top:10px">Appointment required · online appointments available</p></div>
<div class="office" data-r style="--d:.24s"><h3>Follow along</h3>{social()}</div></div>'''
    body=phero('Contact us',f'Let’s open your {hl("file.")}','Contact Sermons Law, PLLC in Orange Park, FL',f'Call <a href="{TEL}">{PHONE}</a>, email <a href="mailto:{EMAIL}">{EMAIL}</a>, or send the consultation request below. Service area: {SERVICE_AREA}.','sign-close','Contact','Find the oval sign',extra=f'<div class="btns">{btn_call()}</div>')+f'''
<section class="sec tight"><div class="wrap contact">{form}{side}</div></section>
<section class="sec tight" style="padding-top:0"><div class="wrap"><iframe class="map" title="Map of Sermons Law, 1543 Kingsley Ave, Orange Park" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q={LAT},{LNG}&amp;z=16&amp;output=embed"></iframe></div></section>'''
    add('contact.html',f'Contact & Consultation | {NAME}, Orange Park FL',f'Request a consultation with Sermons Law. Call {PHONE} (Mon–Fri 8:30–5 ET) or email {EMAIL}. Main office: {ADDR1}, Orange Park, FL 32073.',body,cur='contact.html',ld=[bc_ld([('Contact','contact.html')])])
contact()
add('404.html',f'Page not found | {SHORT}','This page isn’t in the file.',f'''<section class="nf"><div class="narrow"><div class="stamp">Not found<br><b>404</b></div><h1 class="split-h">This page isn’t in the file.</h1><p class="lead" style="margin-inline:auto">It may have been moved or never existed. Try one of these instead.</p><div class="btns" style="justify-content:center"><a class="btn" href="index.html">{I["home"]}<span>Home</span></a><a class="btn ghost" href="practice-areas.html">{I["folder"]}<span>Practice areas</span></a><a class="btn ghost" href="contact.html">{I["phone"]}<span>Contact</span></a></div></div></section>''')
# ---------- write
for fname,title,desc,body,k in PAGES:
    h=page(fname,title,desc,body,k.get('cur'),k.get('ld',()),veil=k.get('veil',False),egg=(fname=='index.html'))
    if fname=='404.html':
        def absu(m):
            a,v=m.group(1),m.group(2)
            if a=='srcset': return f'{a}="'+', '.join(BASE+x.strip() for x in v.split(','))+'"'
            return f'{a}="{BASE}{v}"'
        h=re.sub(r'(href|src|srcset)="(?!https?:|tel:|mailto:|sms:|#|data:)([^"]+)"',absu,h)
        h=h.replace('<meta name="robots" content="index,follow">','<meta name="robots" content="noindex">')
    (OUT/fname).write_text(h,encoding='utf-8')
# OG image
og=Image.new('RGB',(1200,630),'#FBF7EE')
ph=Image.open(A/'img'/'office-desk-1600.webp').convert('RGB'); r=max(560/ph.width,630/ph.height); ph=ph.resize((int(ph.width*r)+1,int(ph.height*r)+1)); og.paste(ph.crop(((ph.width-560)//2,0,(ph.width-560)//2+560,630)),(640,0))
dr=ImageDraw.Draw(og)
lk=Image.open(BR/'png'/'sermons-lockup-navy-1200.png').convert('RGBA'); lk=lk.resize((540,int(lk.height*540/lk.width))); og.paste(lk,(50,70),lk)
def font(sz,bold=True):
    try: return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',sz)
    except Exception: return ImageFont.load_default()
dr.text((50,270),'Probate, estates, family',font=font(38),fill='#2D2D72'); dr.text((50,318),'law & civil litigation',font=font(38),fill='#2D2D72')
dr.text((50,390),'Orange Park · Jacksonville · Florida',font=font(24,False),fill='#5A5D78')
dr.rounded_rectangle((50,455,470,515),radius=30,fill='#2D2D72'); dr.text((76,470),f'{PHONE}  ·  {RATING} on Google',font=font(22,False),fill='white')
dr.rectangle((50,540,250,546),fill='#FFF3A8')
og.save(A/'og-image.jpg',quality=86)
(OUT/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
urls=[p[0] for p in PAGES if p[0]!='404.html']
(OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{"" if u=="index.html" else u}</loc><lastmod>2026-11-30</lastmod></url>' for u in urls)+'</urlset>\n')
L=[f'# {NAME}','',f'> {ABOUT} {ABOUT2}','','Note: this is a design preview by RGWebD. Official site: '+SITE,'','## Key facts',f'- Main office: {ADDR1}, {CITY}, {REGION} {ZIP} (geo {LAT}, {LNG})',f'- San Marco office (as listed on their website): {JAX_ADDR}, {JAX_CITY}, {REGION} {JAX_ZIP}, phone {PHONE2}',f'- Main phone: {PHONE}',f'- Email: {EMAIL}','- Hours: Monday–Friday 8:30 AM–5 PM Eastern; closed weekends; appointment required',f'- Google rating: {RATING} from {RCOUNT} reviews','- Awards: 2023 Best of Clay (Clay Today), Civil Attorney category, First Place Winner: Markus Sermons; 2024 Best of Clay (Clay Today)',f'- Service area: {SERVICE_AREA}; cities named: '+', '.join(CITIES),'','## Practice areas']
L+=[f'- [{a[1]}]({BASE}{area_href(a[0])}): '+', '.join(a[4]) for a in AREAS]
L+=['','## Florida probate basics (from the firm\'s probate page)','- Any interested party can open a case: '+'; '.join(OPENERS),'- A case begins when a Petition for Administration is filed.','- Formal administration: estate worth more than $75,000, or a personal representative must be appointed.','- Summary administration: estate worth less than $75,000, or the decedent has been deceased for more than two years.','- Average length: four to eight months.','- Creditors: generally two years from death; 30 days after a Notice to Creditors; 90 days from first publication for creditors who cannot be located.']
L+=['','## People']+[f'- {t["name"]}, {t["role"]}' for t in TEAM]
L+=['','## Pages']+[f'- [{t.split(" | ")[0]}]({BASE}{"" if f=="index.html" else f})' for f,t,_,_,_ in PAGES if f!='404.html']
L+=['','## Notice',DISCLAIMER]
(OUT/'llms.txt').write_text('\n'.join(L)+'\n',encoding='utf-8')
(OUT/'.nojekyll').write_text('')
(OUT/'README.md').write_text(f'# {SHORT}: design preview\n\nA design preview website built by RGWebD for {NAME}. Not the official site ({SITE}).\n\nGenerated by `_generator/build.py`.\n')
g=OUT/'_generator'; g.mkdir()
for f in ['build.py','data.py','icons.py','photos.json','qa.py']:
    if (GEN/f).exists(): shutil.copy(GEN/f,g/f)
shutil.copytree(GEN/'src',g/'src')
print('pages',len(PAGES),'built ->',OUT)
