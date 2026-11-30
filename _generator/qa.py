import asyncio,json,sys,glob,os
from playwright.async_api import async_playwright
BASE=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8109/'
TAG=sys.argv[2] if len(sys.argv)>2 else 'l'
SHOTS=sys.argv[3] if len(sys.argv)>3 else 'some'
SITE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','site')
WORK=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','work')
PAGES=sorted(os.path.basename(p) for p in glob.glob(SITE+'/*.html') if not p.endswith('404.html'))
PAGES.remove('index.html'); PAGES=['index.html']+PAGES+['404.html']
SHOOT={'index.html','probate.html','practice-areas.html','team.html','contact.html','why-hire-us.html'}
JS=r'''()=>{const o={};o.sw=document.documentElement.scrollWidth;o.vw=innerWidth;
o.broken=[...document.images].filter(i=>i.complete&&i.naturalWidth===0&&i.getAttribute('src')).map(i=>i.src).slice(0,5);
o.ld=[...document.querySelectorAll('script[type="application/ld+json"]')].map(s=>{try{return JSON.parse(s.textContent)}catch(e){return 'BAD'}});
const names=[...document.querySelectorAll('main img')].map(i=>(i.getAttribute('src')||'').split('/').pop().replace(/-(800|1600)\.webp$/,'')).filter(n=>n&&!/sermons-/.test(n));
const c={};names.forEach(n=>c[n]=(c[n]||0)+1);o.dups=Object.keys(c).filter(k=>c[k]>1);
o.counters=[...document.querySelectorAll('[data-count]')].map(e=>e.textContent);
o.hidden=[...document.querySelectorAll('[data-r]')].filter(e=>!e.closest('[hidden]')&&getComputedStyle(e).opacity<0.5).length;
const t=document.body.innerText;o.ph=/\{[A-Za-z_]+\}|undefined|NaN/.test(t);o.star=t.includes('★');
o.banned=/\b(expert|specialist|board[- ]certified|guarantee)/i.test(t.replace(/do not guarantee a similar outcome|not a promise/gi,''));
o.wide=[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.right>innerWidth+1&&getComputedStyle(e).position!=='fixed'&&r.width>0&&!e.closest('.marq,.veil,.tlb,.nav,.mnav,.gtabs,.cta .bg,.hero-bg')}).slice(0,4).map(e=>(e.className&&e.className.baseVal!==undefined?e.className.baseVal:e.className)||e.tagName);
return o}'''
async def run():
    fails=0
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for vw,vh,mob in [(1440,900,False),(390,844,True)]:
            for rm in (['no-preference','reduce'] if vw==390 else ['no-preference']):
                ctx=await b.new_context(viewport={'width':vw,'height':vh},is_mobile=mob,has_touch=mob,device_scale_factor=1,reduced_motion=rm)
                await ctx.add_init_script("try{sessionStorage.setItem('sl-intro','1')}catch(e){}")
                for pg_ in PAGES:
                    pg=await ctx.new_page(); errs=[]
                    pg.on('console',lambda m: errs.append(m.text) if m.type=='error' and 'maps' not in m.text.lower() else None); pg.on('pageerror',lambda e: errs.append(str(e)))
                    try: await pg.goto(BASE+pg_,wait_until='load',timeout=90000)
                    except Exception as e: errs.append('goto '+str(e)[:80])
                    y=0
                    while y < await pg.evaluate('document.body.scrollHeight'):
                        await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(60); y+=600
                    await pg.wait_for_timeout(2300)
                    r=await pg.evaluate(JS); extra=[]
                    for o in r['ld']:
                        if o!='BAD' and isinstance(o.get('@type'),list) and 'LegalService' in o['@type']:
                            if o.get('aggregateRating',{}).get('reviewCount')!=196: extra.append('rating')
                    if pg_=='index.html' and vw==390 and rm=='no-preference':
                        await pg.evaluate('scrollTo(0,0)'); await pg.click('.burger'); await pg.wait_for_timeout(500)
                        if not await pg.evaluate("document.querySelector('.mnav').classList.contains('open')&&getComputedStyle(document.querySelector('.mnav')).visibility!=='hidden'"): extra.append('mnav')
                        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
                    if pg_=='index.html' and vw==1440:
                        await pg.click('.chips button >> nth=0'); await pg.wait_for_timeout(300)
                        if 'Probate' not in await pg.inner_text('.fres'): extra.append('finder')
                        await pg.click('.chips button >> nth=11'); await pg.wait_for_timeout(300)
                        if 'Traffic' not in await pg.inner_text('.fres'): extra.append('finder2')
                        await pg.click('.folder .tabs button >> nth=2'); await pg.wait_for_timeout(900)
                        if not await pg.evaluate("document.querySelectorAll('.folder .sheet')[2].classList.contains('on')"): extra.append('folder')
                    if pg_=='probate.html' and vw==1440:
                        await pg.click('#gt2'); await pg.wait_for_timeout(300)
                        await pg.click('.yn[data-q=v] button[data-v=n]'); await pg.click('.yn[data-q=p] button[data-v=n]'); await pg.wait_for_timeout(200)
                        if 'Summary' not in await pg.inner_text('.verdict'): extra.append('quiz')
                        await pg.click('.yn[data-q=p] button[data-v=y]'); await pg.wait_for_timeout(200)
                        if 'formal' not in (await pg.inner_text('.verdict')).lower(): extra.append('quiz2')
                        await pg.click('#gt3'); await pg.click('.toggle button[data-will=i]'); await pg.wait_for_timeout(200)
                        if not await pg.evaluate("!document.querySelector('div[data-will=i]').hidden&&document.querySelector('div[data-will=t]').hidden&&document.querySelectorAll('.toggle button').length==2&&[...document.querySelectorAll('.toggle button')].every(b=>b.offsetParent)"): extra.append('toggle')
                        await pg.click('#gt4'); await pg.click('.mk >> nth=0'); await pg.wait_for_timeout(300)
                        if '30 days' not in await pg.inner_text('.tl-t'): extra.append('tline')
                        await pg.click('#gp4 .gnext'); await pg.wait_for_timeout(300)
                        if await pg.evaluate("document.getElementById('gp5').hidden"): extra.append('gnext')
                    if pg_=='contact.html' and vw==1440:
                        await pg.goto(BASE+'contact.html?topic=Probate#consult'); await pg.wait_for_timeout(500)
                        await pg.fill('#f-first','Test'); await pg.fill('#f-last','User'); await pg.fill('#f-email','t@e.st'); await pg.fill('#f-phone','555'); await pg.fill('#f-desc','Hello there')
                        m=await pg.evaluate("document.getElementById('consult-form')._build()")
                        if 'info@sermonsfirm.com' not in m or 'Test%20User' not in m or 'Probate' not in m: extra.append('form')
                    if pg_=='why-hire-us.html' and vw==1440:
                        await pg.click('.strip .gi >> nth=0'); await pg.wait_for_timeout(600)
                        if not await pg.evaluate("document.querySelector('.tlb').classList.contains('open')&&document.querySelector('.tlb img').naturalWidth>0"): extra.append('lightbox')
                        await pg.keyboard.press('Escape')
                    bad=(r['sw']>r['vw'] or r['broken'] or 'BAD' in r['ld'] or r['dups'] or r['ph'] or r['star'] or errs or r['hidden'] or r['wide'] or extra or r['banned'])
                    fails+=bool(bad)
                    print(('FAIL ' if bad else 'ok   ')+f"{vw} {rm[:4]} {pg_:22} sw={r['sw']} ld={len(r['ld'])} dups={r['dups']} cnt={r['counters']} hid={r['hidden']} wide={r['wide']} x={extra} err={errs[:2]} broken={r['broken']} star={r['star']} ban={r['banned']}",flush=True)
                    if rm=='no-preference' and (SHOTS=='all' or pg_ in SHOOT):
                        await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(700)
                        await pg.screenshot(path=f'{WORK}/qa-{TAG}-{vw}-{pg_[:-5]}.png',full_page=True)
                        await pg.screenshot(path=f'{WORK}/qa-{TAG}-{vw}-{pg_[:-5]}-top.png')
                    await pg.close()
                await ctx.close()
        await b.close()
    print('FAILS',fails)
asyncio.run(run())
