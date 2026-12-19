import asyncio,json,sys
from playwright.async_api import async_playwright
import os,re,glob,xml.etree.ElementTree as ET
sys.path.insert(0,os.path.dirname(__file__));from serve import start
F=start()
AUD=r"""()=>{const o={};const q=s=>[...document.querySelectorAll(s)];
o.title=document.title;o.lang=document.documentElement.lang;
o.desc=(document.querySelector('meta[name=description]')||{}).content;
o.ogt=(document.querySelector('meta[property="og:title"]')||{}).content;
o.canon=(document.querySelector('link[rel=canonical]')||{}).href||null;
o.h1=q('h1').map(h=>h.textContent.trim().slice(0,60));
const hs=q('h1,h2,h3,h4,h5,h6').filter(h=>h.offsetParent!==null||h.getClientRects().length).map(h=>+h.tagName[1]);let skip=[];for(let i=1;i<hs.length;i++)if(hs[i]>hs[i-1]+1)skip.push(hs[i-1]+'>'+hs[i]);o.hskip=[...new Set(skip)];
o.imgNoAlt=q('img').filter(i=>!i.hasAttribute('alt')).length;
o.imgEmptyAltVisibleNoHidden=q('img[alt=""]').filter(i=>!i.closest('[aria-hidden=true]')).length;
o.svgNoName=q('svg').filter(s=>!s.closest('[aria-hidden=true]')&&s.getAttribute('aria-hidden')!=='true'&&!s.getAttribute('aria-label')&&!s.closest('[aria-label],[role=img]')&&!s.querySelector('title')&&!s.closest('symbol,defs')&&s.getClientRects().length&&!s.closest('a,button')).length;
o.linksNoName=q('a').filter(a=>!(a.textContent.trim()||a.getAttribute('aria-label')||a.querySelector('img[alt]:not([alt=""])'))).map(a=>a.outerHTML.slice(0,80)).slice(0,5);
o.btnNoName=q('button').filter(a=>!(a.textContent.trim()||a.getAttribute('aria-label'))).map(a=>a.outerHTML.slice(0,80)).slice(0,5);
o.badHash=q('a[href^="#"]').map(a=>a.getAttribute('href')).filter(h=>h.length>1&&!document.getElementById(h.slice(1))).slice(0,5);
o.hreflang=q('link[rel=alternate][hreflang]').map(l=>l.hreflang+'='+l.href);o.robots=(document.querySelector('meta[name=robots]')||{}).content;
const ids={};q('[id]').forEach(e=>ids[e.id]=(ids[e.id]||0)+1);o.dupIds=Object.entries(ids).filter(([k,v])=>v>1).map(([k,v])=>k+'×'+v).slice(0,8);
o.ext=q('a[href^="http"]').filter(a=>a.target==='_blank'&&!/noopener/.test(a.rel)).length;
o.inputsNoLabel=q('input,select,textarea').filter(i=>i.type!=='hidden'&&!(i.labels&&i.labels.length)&&!i.getAttribute('aria-label')&&!i.getAttribute('aria-labelledby')).map(i=>i.outerHTML.slice(0,80));
o.ld=q('script[type="application/ld+json"]').map(s=>{try{const j=JSON.parse(s.textContent);return j['@graph']?j['@graph'].map(x=>x['@type']).join('+'):j['@type']+':'+(j.name||'')}catch(e){return 'INVALID'}});
o.words=document.querySelector('main')?document.querySelector('main').innerText.split(/\s+/).length:0;
o.main=q('main').length;o.nav=q('nav').length;o.footer=q('footer').length;
return o}"""
SL={'fr':{'projets':'projets','donnees':'donnees','demarche':'demarche'},'en':{'projets':'projects','donnees':'data','demarche':'approach'}}
def path(r,l):
    b='en/' if l=='en' else ''
    if r=='accueil': return b
    if r in SL[l]: return b+SL[l][r]+'/'
    return b+SL[l]['projets']+'/'+r+'/'
SITE='https://massfr.github.io/atlas-totalenergies/'
def static_checks(ids):
    """Ce que lit un robot sans JavaScript : le HTML enregistré dans docs/."""
    pb=[];titles={}
    for l in ('fr','en'):
        for r in ['accueil','projets','donnees','demarche']+ids:
            f='docs/'+path(r,l)+'index.html'
            if not os.path.isfile(f): pb.append((f,'absent'));continue
            h=open(f,encoding='utf-8').read()
            t=re.search(r'<title>([^<]+)</title>',h);d=re.search(r'<meta name="description" content="([^"]+)"',h)
            c=re.search(r'<link rel="canonical" href="([^"]+)"',h);lg=re.search(r'<html lang="(\w+)"',h)
            n1=len(re.findall(r'<h1[\s>]',h));al=re.findall(r'hreflang="([^"]+)"',h)
            main=re.sub(r'<[^>]+>',' ',h[h.find('<main'):h.find('</main>')]);words=len(main.split())
            e=[]
            if not t: e.append('title')
            else: titles.setdefault(t.group(1),[]).append(f)
            if not d or not (50<=len(d.group(1))<=320): e.append('description %s'%(len(d.group(1)) if d else 0))
            if not c or c.group(1)!=SITE+path(r,l): e.append('canonical %s'%(c and c.group(1)))
            if not lg or lg.group(1)!=l: e.append('lang')
            if n1!=1: e.append('h1 x%d'%n1)
            if sorted(al)!=['en','fr','x-default']: e.append('hreflang %s'%al)
            if words<80: e.append('peu de texte %d'%words)
            if 'og-image.jpg' not in h: e.append('og:image')
            if e: pb.append((f,e))
    dup=[(t,v[:2]) for t,v in titles.items() if len(v)>1]
    sm=ET.parse('docs/sitemap.xml').getroot();locs=[u[0].text for u in sm]
    miss=[u for u in locs if not os.path.isfile('docs/'+u[len(SITE):]+'index.html')]
    print('STATIQUE pages',sum(len(v) for v in titles.values()),'problèmes',pb[:8],'titres en double',dup[:3])
    print('SITEMAP',len(locs),'adresses, introuvables',miss[:3],'| robots.txt',os.path.isfile('docs/robots.txt'),'| og-image',os.path.isfile('docs/og-image.jpg'),'| 404',os.path.isfile('docs/404.html'))
    h4=open('docs/404.html',encoding='utf-8').read();print('404 noindex','noindex' in h4)
    return pb or dup or miss
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        pg=await b.new_page(viewport={'width':1280,'height':900},locale='fr-FR'); pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append('console:'+m.text) if m.type=='error' and 'fonts' not in m.text else None)
        await pg.goto(F); await pg.wait_for_timeout(800)
        ids=await pg.evaluate("P.map(p=>p.id)")
        bad_static=static_checks(ids)
        routes=[(l,r) for l in ('fr','en') for r in ['accueil','projets','donnees','demarche']+ids]
        titles={};descs={};probs=[]
        for l,r in routes:
            await pg.goto(F+path(r,l)); await pg.wait_for_timeout(250)
            o=await pg.evaluate(AUD)
            titles.setdefault(o['title'],[]).append(r); descs.setdefault(o['desc'],[]).append(r)
            bad={k:v for k,v in o.items() if (k in('imgNoAlt','imgEmptyAltVisibleNoHidden','svgNoName','ext') and v) or (k in('linksNoName','btnNoName','badHash','dupIds','inputsNoLabel','hskip') and v) or (k=='h1' and len(v)!=1)}
            if l=='fr' and r in('accueil','tyra') or l=='en' and r=='donnees': print(l,r,json.dumps({k:o[k] for k in ('title','desc','lang','h1','ld','canon','hreflang','words')},ensure_ascii=False)[:600])
            if o['canon']!=SITE+path(r,l) or o['lang']!=l or len(o['hreflang'])!=3: bad['url']=[o['canon'],o['lang'],len(o['hreflang'])]
            if bad: probs.append((l+':'+r,bad))
        print('DUP TITLES',[ (t,v[:3]) for t,v in titles.items() if len(v)>1][:5])
        print('DUP DESCS',[ (t[:50] if t else t,len(v)) for t,v in descs.items() if len(v)>1][:5])
        for r,bd in probs[:15]: print('PB',r,json.dumps(bd,ensure_ascii=False)[:400])
        print('n probs',len(probs)); print('ERR',errs[:5])
        # EN
        await pg.goto(F+'projets/tyra/'); await pg.wait_for_timeout(300)
        await pg.click('#bl'); await pg.wait_for_timeout(400)
        print('bascule EN',await pg.evaluate("[location.pathname,document.documentElement.lang,document.title,document.querySelector('link[rel=canonical]').href]"))
        await pg.go_back(); await pg.wait_for_timeout(300); print('retour',await pg.evaluate("[location.pathname,document.documentElement.lang]"))
        await pg.goto(F+'#mero-4'); await pg.wait_for_timeout(400); print('ancienne adresse #mero-4 ->',await pg.evaluate("location.pathname+' '+document.title"))
        await pg.goto(F+'projets/'); await pg.wait_for_timeout(300); await pg.click('a.pt-a a, .pt-a a'); await pg.wait_for_timeout(300); print('lien interne ->',await pg.evaluate("location.pathname"))
        r=await pg.goto(F+'projets/nexiste-pas/'); await pg.wait_for_timeout(300); print('404',r.status,await pg.evaluate("[document.querySelector('h1').textContent,document.querySelector('meta[name=robots]').content]"))
        print('ERR fin',errs[:5])
        if bad_static or probs: sys.exit(1)
        await b.close()
asyncio.run(main())
