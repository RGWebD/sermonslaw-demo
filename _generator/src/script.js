(()=>{const d=document,RM=matchMedia('(prefers-reduced-motion: reduce)').matches,$=(s,c=d)=>c.querySelector(s),$$=(s,c=d)=>[...c.querySelectorAll(s)];
d.documentElement.classList.add('js');
/* live status: America/New_York, Mon–Fri 8:30–5 */
const H={1:[510,1020],2:[510,1020],3:[510,1020],4:[510,1020],5:[510,1020]},DN=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
function etNow(t=new Date()){const p=Object.fromEntries(new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'short',hour:'numeric',minute:'numeric',hourCycle:'h23'}).formatToParts(t).map(x=>[x.type,x.value]));return{day:['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(p.weekday),min:(+p.hour%24)*60+ +p.minute}}
function status(){const n=etNow(),h=H[n.day];let st,t;
 if(h&&n.min>=h[0]&&n.min<h[1]){st='open';t='Office open now · until 5 PM ET'}
 else if(h&&n.min<h[0]){st='closed';t='Office closed · opens today at 8:30 AM ET'}
 else{let k=1;while(!H[(n.day+k)%7])k++;st='closed';t='Office closed · opens '+(k===1?'tomorrow':DN[(n.day+k)%7])+' at 8:30 AM ET'}
 $$('[data-status]').forEach(s=>{s.classList.remove('open','closed');s.classList.add(st);s.querySelector('span').textContent=t});
 $$('.hours tr').forEach(r=>r.classList.toggle('today',+r.dataset.d===n.day))}
status();setInterval(status,60000);
/* header, highlighter progress, mobile bar */
const hdr=$('.hdr'),mbar=$('.mbar');let tk=false;
function onScroll(){const y=scrollY,h=d.documentElement.scrollHeight-innerHeight;hdr&&hdr.classList.toggle('solid',y>20);mbar&&mbar.classList.toggle('show',y>innerHeight*.5);d.documentElement.style.setProperty('--p',h>0?(y/h).toFixed(4):0);tk=false}
addEventListener('scroll',()=>{if(!tk){tk=true;requestAnimationFrame(onScroll)}},{passive:true});onScroll();
/* mobile nav */
const bg=$('.burger'),mn=$('.mnav');
function setNav(o){bg.setAttribute('aria-expanded',o);bg.setAttribute('aria-label',o?'Close menu':'Open menu');mn.classList.toggle('open',o);mn.setAttribute('aria-hidden',!o);d.body.style.overflow=o?'hidden':''}
bg&&bg.addEventListener('click',()=>setNav(bg.getAttribute('aria-expanded')!=='true'));
mn&&$$('a',mn).forEach(a=>a.addEventListener('click',()=>setNav(false)));
d.addEventListener('keydown',e=>{if(e.key==='Escape'&&mn&&mn.classList.contains('open'))setNav(false)});
/* split headings */
$$('.split-h').forEach(h=>{let i=0;const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const f=d.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(w=>{if(!w)return;if(/^\s+$/.test(w)){f.appendChild(d.createTextNode(w));return}const o=d.createElement('span');o.className='w';const s=d.createElement('span');s.style.setProperty('--wi',i++);s.textContent=w;o.appendChild(s);f.appendChild(o)});c.replaceWith(f)}else if(c.nodeType===1&&!c.classList.contains('sr')&&c.tagName!=='BR'){if(c.classList.contains('hl')){const o=d.createElement('span');o.className='w';const s=d.createElement('span');s.style.setProperty('--wi',i++);c.replaceWith(o);s.appendChild(c);o.appendChild(s)}else walk(c)}})};walk(h)});
/* reveals */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');$$('.hl,.sigdraw',e.target).forEach(x=>x.classList.add('in'));io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px',threshold:.06});
$$('[data-r],.split-h,.hl').forEach(el=>RM?el.classList.add('in'):io.observe(el));if(RM)$$('.sigdraw').forEach(x=>x.classList.add('in'));
/* counters (no separators: exact figures) */
function count(el){const v=+el.dataset.v,dec=+(el.dataset.dec||0);const fmt=x=>dec?x.toFixed(dec):String(Math.round(x));if(RM){el.textContent=fmt(v);return}const t0=performance.now(),D=1800;(function f(t){const k=Math.min(1,(t-t0)/D),e=1-Math.pow(1-k,3);el.textContent=fmt(v*e);if(k<1)requestAnimationFrame(f);else el.textContent=fmt(v)})(t0)}
const nio=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){count(e.target);nio.unobserve(e.target)}}),{threshold:.4});
$$('[data-count]').forEach(c=>nio.observe(c));
/* intro: signature ink reveal, once per session */
const veil=$('.veil');
function go(){$$('.hero,.phero').forEach(p=>p.classList.add('go'))}
if(veil){let seen=false;try{seen=sessionStorage.getItem('sl-intro')==='1';sessionStorage.setItem('sl-intro','1')}catch(e){}
 let fin=false;const done=()=>{if(fin)return;fin=true;veil.classList.add('gone');go()};
 if(RM||seen){veil.classList.add('gone');fin=true;go()}
 else{veil.addEventListener('click',done);d.addEventListener('keydown',e=>{if(e.key==='Escape'||e.key==='Enter')done()},{once:true});requestAnimationFrame(()=>requestAnimationFrame(()=>veil.classList.add('run')));setTimeout(done,2200)}}
else requestAnimationFrame(go);
/* case folder: index tabs flip real photos */
$$('.folder').forEach(f=>{const tabs=$$('.tabs button',f),sh=$$('.sheet',f);let i=0,tm;
 function to(k,user){i=(k+sh.length)%sh.length;sh.forEach((s,j)=>{s.classList.toggle('on',j===i);s.classList.toggle('under',j===(i+1)%sh.length);s.setAttribute('aria-hidden',j!==i)});tabs.forEach((t,j)=>t.setAttribute('aria-selected',j===i));if(user)clearInterval(tm)}
 tabs.forEach((t,j)=>t.addEventListener('click',()=>to(j,true)));to(0);if(!RM)tm=setInterval(()=>to(i+1),5200)});
/* practice-area finder */
const FD=$('#finder-data');
if(FD){const data=JSON.parse(FD.textContent);$$('.finder').forEach(w=>{const res=$('.fres',w);
 $$('.chips button',w).forEach(b=>b.addEventListener('click',()=>{$$('.chips button',w).forEach(x=>x.setAttribute('aria-pressed',x===b));const s=data.sit[+b.dataset.i],a=s.a?data.areas[s.a]:null;
  const topic=encodeURIComponent(s.t),cu=`contact.html?topic=${topic}#consult`;
  res.innerHTML=a?`<span class="ico">${a.icon}</span><span class="grp">${a.group}</span><h3>${a.name}</h3><p>${a.blurb}</p><ul aria-label="Matters in this area">${a.m.map(x=>`<li>${x}</li>`).join('')}</ul><div class="btns"><a class="btn sm" href="${cu}">Ask about this</a><a class="tlink" href="${a.href}">Read more ${data.arrow}</a></div>`
  :`<span class="ico">${data.docicon}</span><span class="grp">Consultation topic</span><h3>${s.t}</h3><p>“${s.t}” is one of the topics listed on their consultation form. Send a short description and the team will let you know how they can help.</p><div class="btns"><a class="btn sm" href="${cu}">Ask about this</a><a class="tlink" href="tel:+19045416492">Call (904) 541-6492 ${data.arrow}</a></div>`;
  res.classList.remove('flash');void res.offsetWidth;res.classList.add('flash')}))})}
/* probate docket guide */
$$('.guide').forEach(g=>{const tabs=$$('.gtabs button',g),panes=$$('.gpane',g);let cur=0;
 function sel(k,focus){cur=Math.max(0,Math.min(panes.length-1,k));tabs.forEach((t,j)=>{t.setAttribute('aria-selected',j===cur);t.tabIndex=j===cur?0:-1;t.classList.toggle('done',j<cur);if(j===cur&&focus)t.focus()});panes.forEach((p,j)=>{p.hidden=j!==cur;p.classList.toggle('on',j===cur)});$$('.gprev',g).forEach(b=>b.disabled=cur===0);$$('.gnext',g).forEach(b=>b.disabled=cur===panes.length-1);
  const tl=$('.tline .bar i',panes[cur]);if(tl){tl.style.width='0';requestAnimationFrame(()=>requestAnimationFrame(()=>{const on=$('.mk[aria-pressed=true]',panes[cur]);tl.style.width=(on?on.dataset.w:100)+'%'}))}
  if(focus===2){const r=g.getBoundingClientRect();if(r.top<0)g.scrollIntoView({behavior:RM?'auto':'smooth',block:'start'})}}
 tabs.forEach((t,i)=>{t.addEventListener('click',()=>sel(i));t.addEventListener('keydown',e=>{const m={ArrowRight:1,ArrowDown:1,ArrowLeft:-1,ArrowUp:-1}[e.key];if(m){e.preventDefault();sel((i+m+tabs.length)%tabs.length,true)}})});
 $$('.gprev',g).forEach(b=>b.addEventListener('click',()=>sel(cur-1,2)));$$('.gnext',g).forEach(b=>b.addEventListener('click',()=>sel(cur+1,2)));
 /* quiz */
 const qz=$('.quiz',g);if(qz){const ans={};const v=$('.verdict',g);
  $$('.yn',qz).forEach(y=>$$('button',y).forEach(b=>b.addEventListener('click',()=>{$$('button',y).forEach(x=>x.setAttribute('aria-pressed',x===b));ans[y.dataset.q]=b.dataset.v;upd()})));
  function upd(){const big=ans.v,old=ans.t,pr=ans.p;let c='',h='',t='';
   if(pr==='y'||big==='y'&&old!=='y'){c='f';h='Points toward formal administration';t='Formal administration is required when the estate is worth more than $75,000 or a personal representative must be appointed. It is the standard process for most estates.'}
   else if(big==='n'||old==='y'){c='s';h='Summary administration may be available';t='Summary administration is available only when the estate is worth less than $75,000 or the decedent has been deceased for more than two years. It is faster and less expensive, but it is not appropriate for every situation.'}
   else{h='Answer the questions above';t='Your answers update this note. It reflects the general rules on the firm’s probate page, not advice about your situation.'}
   v.className='verdict '+c;v.innerHTML=`<b>${h}</b>${t}`}}
 /* testate / intestate */
 $$('.toggle',g).forEach(tg=>{const bs=$$('button',tg),ps=$$('div[data-will]',tg.parentElement);bs.forEach(b=>b.addEventListener('click',()=>{bs.forEach(x=>x.setAttribute('aria-pressed',x===b));ps.forEach(p=>p.hidden=p.dataset.will!==b.dataset.will)}))});
 /* creditor timeline */
 $$('.tline',g).forEach(tl=>{const ms=$$('.mk',tl),bar=$('.bar i',tl),txt=$('.tl-t',tl);ms.forEach(m=>m.addEventListener('click',()=>{ms.forEach(x=>x.setAttribute('aria-pressed',x===m));bar.style.width=m.dataset.w+'%';txt.textContent=m.dataset.t}))});
 sel(0)});
/* review read-more */
$$('.icard.long').forEach(c=>{const b=d.createElement('button');b.type='button';b.className='more';b.textContent='Read the full review';b.setAttribute('aria-expanded','false');$('blockquote',c).after(b);b.addEventListener('click',()=>{const o=c.classList.toggle('open');b.textContent=o?'Show less':'Read the full review';b.setAttribute('aria-expanded',o)})});
/* lightbox (img has no src until opened) */
const lb=$('.tlb');if(lb){const im=$('img',lb),cp=$('figcaption',lb);let last;
 function close(){lb.classList.remove('open');lb.setAttribute('aria-hidden','true');last&&last.focus()}
 $$('[data-full]').forEach(b=>b.addEventListener('click',()=>{last=b;im.src=b.dataset.full;im.alt=b.dataset.alt;cp.textContent=b.dataset.cap;lb.classList.add('open');lb.setAttribute('aria-hidden','false');$('.x',lb).focus()}));
 $('.x',lb).addEventListener('click',close);lb.addEventListener('click',e=>{if(e.target===lb)close()});d.addEventListener('keydown',e=>{if(e.key==='Escape'&&lb.classList.contains('open'))close()})}
/* easter egg: the bookshelf bobblehead nods */
$$('.bob').forEach(b=>{const f=()=>{b.classList.remove('nod');void b.offsetWidth;b.classList.add('nod')};b.addEventListener('click',f);b.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();f()}})});
/* consultation form -> pre-filled email */
const fm=$('#consult-form');if(fm){const tp=new URLSearchParams(location.search).get('topic');const sel=$('#f-topic',fm);if(tp&&sel&&[...sel.options].some(o=>o.value===tp))sel.value=tp;
 fm._build=()=>{const v=n=>(fm.elements[n]&&fm.elements[n].value||'').trim();const nm=[v('first'),v('last')].filter(Boolean).join(' ');
  const body=['Hello Sermons Law,','','I would like to request a consultation.','','Name: '+nm,'Email: '+v('email'),'Phone: '+v('phone'),'Topic: '+v('topic'),'','What I need help with:',v('desc'),'','(Sent from the website consultation form)'].join('\n');
  return 'mailto:info@sermonsfirm.com?subject='+encodeURIComponent('Consultation request: '+(v('topic')||'General')+(nm?' – '+nm:''))+'&body='+encodeURIComponent(body)};
 fm.addEventListener('submit',e=>{e.preventDefault();const er=$('.err',fm);if(!fm.checkValidity()){er.hidden=false;er.textContent='Please add your name, email, phone and a short description.';fm.reportValidity();return}er.hidden=true;location.href=fm._build()})}
})();
