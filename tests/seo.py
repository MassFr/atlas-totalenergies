import asyncio,json,sys
from playwright.async_api import async_playwright
F=''+__import__('pathlib').Path('docs/index.html').resolve().as_uri()+''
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
o.badHash=q('a[href^="#"]').map(a=>a.getAttribute('href')).filter(h=>h.length>1&&!["#accueil","#projets","#donnees","#demarche"].includes(h)&&!P.some(p=>'#'+p.id===h)&&!document.getElementById(h.slice(1))).slice(0,5);
const ids={};q('[id]').forEach(e=>ids[e.id]=(ids[e.id]||0)+1);o.dupIds=Object.entries(ids).filter(([k,v])=>v>1).map(([k,v])=>k+'×'+v).slice(0,8);
o.ext=q('a[href^="http"]').filter(a=>a.target==='_blank'&&!/noopener/.test(a.rel)).length;
o.inputsNoLabel=q('input,select,textarea').filter(i=>i.type!=='hidden'&&!(i.labels&&i.labels.length)&&!i.getAttribute('aria-label')&&!i.getAttribute('aria-labelledby')).map(i=>i.outerHTML.slice(0,80));
o.ld=q('script[type="application/ld+json"]').map(s=>{try{const j=JSON.parse(s.textContent);return j['@type']+':'+(j.name||'')}catch(e){return 'INVALID'}});
o.words=document.querySelector('main')?document.querySelector('main').innerText.split(/\s+/).length:0;
o.main=q('main').length;o.nav=q('nav').length;o.footer=q('footer').length;
return o}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        pg=await b.new_page(viewport={'width':1280,'height':900},locale='fr-FR'); pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append('console:'+m.text) if m.type=='error' and 'fonts' not in m.text else None)
        await pg.goto(F+'#accueil'); await pg.wait_for_timeout(800)
        ids=await pg.evaluate("P.map(p=>p.id)")
        routes=['accueil','projets','donnees','demarche']+ids
        titles={};descs={};probs=[]
        for r in routes:
            await pg.goto(F+'#'+r); await pg.wait_for_timeout(250)
            o=await pg.evaluate(AUD)
            titles.setdefault(o['title'],[]).append(r); descs.setdefault(o['desc'],[]).append(r)
            bad={k:v for k,v in o.items() if (k in('imgNoAlt','imgEmptyAltVisibleNoHidden','svgNoName','ext') and v) or (k in('linksNoName','btnNoName','badHash','dupIds','inputsNoLabel','hskip') and v) or (k=='h1' and len(v)!=1)}
            if r in('accueil','projets','donnees','demarche','tyra'): print(r,json.dumps({k:o[k] for k in ('title','desc','lang','h1','ld','canon','words')},ensure_ascii=False)[:600])
            if bad: probs.append((r,bad))
        print('DUP TITLES',[ (t,v[:3]) for t,v in titles.items() if len(v)>1][:5])
        print('DUP DESCS',[ (t[:50] if t else t,len(v)) for t,v in descs.items() if len(v)>1][:5])
        for r,bd in probs[:15]: print('PB',r,json.dumps(bd,ensure_ascii=False)[:400])
        print('n probs',len(probs)); print('ERR',errs[:5])
        # EN
        await pg.goto(F+'#tyra'); await pg.wait_for_timeout(300)
        await pg.click('[data-lang], .lang, button:has-text("EN")'); await pg.wait_for_timeout(400)
        print('EN',await pg.evaluate("[document.documentElement.lang,document.title,(document.querySelector('meta[name=description]')||{}).content]"))
        await b.close()
asyncio.run(main())
