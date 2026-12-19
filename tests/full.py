import asyncio
from playwright.async_api import async_playwright
import sys,os;sys.path.insert(0,os.path.dirname(__file__));from serve import start
U=start()
SIZES=[('tel-320',320,640),('tel-375',375,667),('tel-390',390,844),('tel-430',430,932),('tel-paysage',844,390),('tab-768',768,1024),('tab-820',820,1180),('tab-paysage',1024,768),('laptop',1280,800),('desk',1440,900),('wide',1920,1080)]
JS="""()=>{const lum=c=>{const m=c.match(/[\\d.]+/g).slice(0,3).map(Number).map(v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)});return .2126*m[0]+.7152*m[1]+.0722*m[2]};
const bgOf=e=>{while(e){const s=getComputedStyle(e);if(s.backgroundImage!=='none'&&e.tagName!=='BODY')return null;const c=s.backgroundColor,m=c.match(/[\\d.]+/g);if(m&&(m.length<4||+m[3]>.9))return c;e=e.parentElement}return getComputedStyle(document.body).backgroundColor};
const bad=[];document.querySelectorAll('main :is(h1,h2,h3,p,span,a,b,small,button,li,td,dt,dd,em)').forEach(e=>{if(![...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()))return;if(e.closest('.ga-hero,.ga-card.ph,.ga-slide,.rw,.ga-mq'))return;const r=e.getBoundingClientRect();if(!r.width)return;const bg=bgOf(e);if(!bg)return;const cs=getComputedStyle(e),f=lum(cs.color),b=lum(bg),ra=(Math.max(f,b)+.05)/(Math.min(f,b)+.05),big=parseFloat(cs.fontSize)>=24||(parseFloat(cs.fontSize)>=18.66&&+cs.fontWeight>=700);if(ra<(big?3:4.5))bad.push([e.textContent.trim().slice(0,22),ra.toFixed(2)])});return bad.slice(0,5)}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        ids=None
        for n,w,h in SIZES:
            pg=await b.new_page(viewport={'width':w,'height':h},locale='fr-FR'); pg.on('pageerror',lambda e:errs.append(n+':'+str(e)))
            await pg.goto(U); await pg.wait_for_timeout(500)
            if ids is None: ids=await pg.evaluate("[...document.querySelectorAll('a.pin')].map(a=>a.dataset.id)")
            res=[]
            for r in ['accueil','projets','donnees','demarche']+ids:
                await pg.evaluate(f"location.hash='#{r}'"); await pg.wait_for_timeout(70)
                sw=await pg.evaluate("document.documentElement.scrollWidth")
                tx=await pg.evaluate("document.getElementById('main').innerText")
                hd=await pg.evaluate("(()=>{const h=document.querySelector('header.top').getBoundingClientRect();return h.height})()")
                if sw>w or 'undefined' in tx or 'NaN' in tx: res.append((r,sw))
            # sticky check
            await pg.evaluate("location.hash='#accueil'"); await pg.wait_for_timeout(200); await pg.mouse.wheel(0,2000); await pg.wait_for_timeout(300)
            top=await pg.evaluate("Math.round(document.querySelector('header.top').getBoundingClientRect().top)")
            # tap targets in header
            small=await pg.evaluate("[...document.querySelectorAll('header a,header button')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&(r.height<40||r.width<40)}).map(e=>e.textContent.trim()||e.id).slice(0,4)")
            print(n,w,'pb' if res else 'OK',res[:3],'header top',top,'h',round(hd),'petites cibles',small)
            await pg.close()
        for sc in ['light','dark']:
            pg=await b.new_page(viewport={'width':1280,'height':900},color_scheme=sc,locale='fr-FR')
            await pg.goto(U); await pg.wait_for_timeout(800); out={}
            for r in ['accueil','projets','donnees','demarche','tyra']:
                await pg.evaluate(f"location.hash='#{r}'"); await pg.wait_for_timeout(1300)
                await pg.evaluate("document.querySelectorAll('.w').forEach(w=>w.classList.add('on'))")
                x=await pg.evaluate(JS)
                if x: out[r]=x
            print('contraste',sc,out or 'OK')
        # EN + interactions
        pg=await b.new_page(viewport={'width':1280,'height':900},locale='en-US'); await pg.goto(U+'en/'); await pg.wait_for_timeout(500)
        print('EN h1',await pg.evaluate("document.querySelector('h1').textContent"))
        await pg.evaluate("location.hash='#projets'"); await pg.wait_for_timeout(300); await pg.click('.lg[data-a=lng]'); await pg.wait_for_timeout(200)
        print('filtre LNG',await pg.evaluate("document.querySelector('.cs-n').textContent"))
        await pg.evaluate("location.hash='#grandpuits'"); await pg.wait_for_timeout(300); await pg.click('sup.fn button'); await pg.wait_for_timeout(300)
        print('note focus',await pg.evaluate("document.activeElement.id"))
        await pg.evaluate("location.hash='#donnees'"); await pg.wait_for_timeout(300); await pg.click('[data-yr=\"2024\"]'); await pg.wait_for_timeout(200)
        print('2024',await pg.evaluate("document.querySelector('#kp b').textContent"))
        await pg.keyboard.press('Tab'); print('clavier focus',await pg.evaluate("document.activeElement.tagName+' '+document.activeElement.textContent.trim().slice(0,20)"))
        print('erreurs',errs)
        await b.close()
asyncio.run(main())
