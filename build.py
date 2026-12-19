import re
B='data/source.html'; L=open(B,encoding='utf-8').read().split('\n')
idx=lambda pre:[i for i,l in enumerate(L) if l.startswith(pre)][0]
svg=L[idx('<svg width="0"')]
i0=idx('const IMGS='); j=idx('const GLOSS=')
while L[j].strip()!='];': j+=1
data='\n'.join(L[i0:j+1])
d0=idx('const D={'); d1=d0
while not L[d1].startswith('};'): d1+=1
Dsrc='\n'.join(L[d0:d1+1])
core=open('src/core.js',encoding='utf-8').read().replace('/*__D__*/',Dsrc)
core=core.replace("<small>${lang==='fr'?'kbep/j':'kboe/d'}</small></b><span>${fx(d('f3'))}${NOTES.includes(6)?'':''}</span>","")
core=core.replace(" ft:['Site personnel"," dl:['Survolez un point pour le voir, cliquez pour ouvrir sa fiche.','Hover a dot to see it, click to open its page.'],\n grpP:['En millions de dollars. Les variations sont calculées par rapport à l’année précédente.','In millions of dollars. Changes are calculated against the previous year.'],\n ft:['Site personnel",1)
core=core.replace("addEventListener('hashchange',()=>render(true));","addEventListener('hashchange',()=>render(true));\ndocument.addEventListener('click',e=>{const j=e.target.closest('a[data-jump]');if(j){e.preventDefault();const t=$(j.dataset.jump);t&&t.scrollIntoView({behavior:RM?'auto':'smooth'});return}const a=e.target.closest('a[data-a2]');if(a){st.act=a.dataset.a2;st.pg=0}},true);")
TE_CSS=""":root{--ep:#006FE6;--lng:#00909F;--power:#3A9617;--rc:#CC5F00;--ms:#9B13D5;--te:linear-gradient(90deg,#FF0000,#FF7800,#FFD700,#BEDD00,#5FD530,#00C1CE,#007EFF,#9B13D5)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--ep:#3D9BFF;--lng:#00C1CE;--power:#5FD530;--rc:#FF7800;--ms:#C36BF0}}
:root[data-theme="dark"]{--ep:#3D9BFF;--lng:#00C1CE;--power:#5FD530;--rc:#FF7800;--ms:#C36BF0}
header.top:after{content:"";position:absolute;left:0;right:0;bottom:-3px;height:3px;background:var(--te);pointer-events:none}
.brand i{background:conic-gradient(from 200deg,#FF0000,#FF7800,#FFD700,#BEDD00,#5FD530,#00C1CE,#007EFF,#9B13D5,#FF0000)!important}
figure.ill img{aspect-ratio:16/9}
figure.rph{margin:0}figure.rph img{width:100%;border-radius:8px;aspect-ratio:auto}figure.rph figcaption{font-size:12px}
"""
base_css=open('src/style.css',encoding='utf-8').read()
fix_css='''.frow>div>span{display:block}
.mapwrap{position:relative}
@media (max-width:700px){.mapwrap .pin .d{r:9px}.mapwrap .pin .ring{r:15px}.mapwrap .pin .hit{r:24px}}
'''
base_css=base_css.replace('.frow span{','.frow>div>span{').replace('.facts span{','.facts>div>span{').replace('.pull{font:','.read .pull{font:')
meta=[l for l in L[:40] if l.startswith('<meta') or l.startswith('<script type="application/ld+json"')]
FONTS={'A':'family=Geist:wght@300..700','B':'family=Urbanist:wght@300..700','C':'family=Inter+Tight:wght@300..600'}
NAMES={'A':'Atlas proposition 1','B':'Atlas proposition 2','C':'Atlas proposition 3'}
scenes=open('src/scenes.js',encoding='utf-8').read()+'\n'+open('src/photos.js',encoding='utf-8').read()
RESP_CSS="""
/* mobile : l'en-tête se replie quand on descend, revient quand on remonte */
header.top{transition:transform .25s ease}html.hdn header.top{transform:translateY(calc(-100% - 4px))}
@media (prefers-reduced-motion:reduce){header.top{transition:none}}
img,svg,video{max-width:100%}
.tw{overflow-x:auto;-webkit-overflow-scrolling:touch}
"""
HDN_JS="""(function(){let y0=scrollY,tk=0;const R=document.documentElement,mq={get matches(){const h=document.querySelector('header.top');return !!h&&h.offsetHeight>80}};addEventListener('scroll',()=>{if(tk)return;tk=requestAnimationFrame(()=>{tk=0;const y=scrollY,h=document.querySelector('header.top');if(!mq.matches||y<140||(h&&h.contains(document.activeElement)&&document.activeElement!==document.body)){R.classList.remove('hdn')}else if(y>y0+6){R.classList.add('hdn')}else if(y<y0-6){R.classList.remove('hdn')}y0=y})},{passive:true});addEventListener('popstate',()=>R.classList.remove('hdn'))})();"""
import json, os, shutil
ROOT='/atlas-totalenergies/'
v='A'
home=open(f'src/home{v}.js',encoding='utf-8').read()+'\n'+open('src/globe.js',encoding='utf-8').read()
app=core.replace('/*__HOME__*/',home)
vcss=open(f'src/{v}.css',encoding='utf-8').read()
for x in ('projets','donnees','demarche','en','assets'):
    shutil.rmtree('docs/'+x,ignore_errors=True)
os.makedirs('docs/assets',exist_ok=True)
css=base_css+'\n'+fix_css+'\n'+vcss+'\n'+TE_CSS+'\n'+RESP_CSS
open('docs/assets/app.css','w',encoding='utf-8').write(css)
sprite=svg.replace('<svg width="0"','<svg id="sprite" width="0"',1)
js='if(!document.getElementById("sprite"))document.body.insertAdjacentHTML("afterbegin",'+json.dumps(sprite,ensure_ascii=False)+');\n'+data+'\n'+scenes+'\n'+app+'\n'+HDN_JS
# photos du rapport plus utilisées : on retire les données
k=js.find('const IMGS=')
if k>=0: e=js.find('\n',k); js=js[:k]+'const IMGS={};'+js[e:]
open('docs/assets/app.js','w',encoding='utf-8').write(js)
CAN='https://massfr.github.io'+ROOT
OG=CAN+'og-image.jpg'
shell=f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Atlas des projets TotalEnergies</title>
<meta name="description" content="">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="author" content="Massimo Feltrin">
<meta name="theme-color" content="#ED0000">
<link rel="canonical" href="{CAN}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Atlas des projets TotalEnergies">
<meta property="og:title" content="">
<meta property="og:description" content="">
<meta property="og:url" content="{CAN}">
<meta property="og:locale" content="fr_FR">
<meta property="og:image" content="{OG}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Atlas des projets TotalEnergies : carte en courbes de niveau et titre Comprendre TotalEnergies à travers 58 projets">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="">
<meta name="twitter:description" content="">
<meta name="twitter:image" content="{OG}">
<link rel="icon" href="{ROOT}favicon.svg" type="image/svg+xml">
<link rel="sitemap" type="application/xml" href="{ROOT}sitemap.xml">
<script type="application/ld+json" id="ld">{{}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{FONTS[v]}&display=swap">
<link rel="stylesheet" href="{ROOT}assets/app.css?v=__V__">
<script src="{ROOT}assets/app.js?v=__V__" defer></script>
</head>
<body>
<a class="sr" href="#main" onclick="document.getElementById('main').focus();return false">Aller au contenu</a>
<header class="top"><div class="wrap in"><a class="brand" href="{ROOT}"><i aria-hidden="true"></i><span id="brand"></span></a><nav class="main" id="nav" aria-label="Navigation"></nav><div class="tools"><button id="bl" type="button"></button><button id="bt" type="button"></button></div></div></header>
<main id="main" tabindex="-1"></main>
<footer><div class="wrap"><span id="ft"></span><span>massimofeltrin13@gmail.com</span></div></footer>
</body>
</html>
"""
import hashlib
ver=hashlib.sha1((css+js).encode()).hexdigest()[:8]
shell=shell.replace('__V__',ver)
open('docs/index.html','w',encoding='utf-8').write(shell)
open('docs/favicon.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF0000"/><stop offset=".3" stop-color="#FFD700"/><stop offset=".55" stop-color="#5FD530"/><stop offset=".75" stop-color="#007EFF"/><stop offset="1" stop-color="#9B13D5"/></linearGradient></defs><circle cx="16" cy="16" r="15" fill="url(#g)"/><circle cx="16" cy="16" r="6" fill="#fff"/></svg>')
print('assets',len(css),len(js),ver)
import subprocess,sys
r=subprocess.run([sys.executable,'prerender.py'])
sys.exit(r.returncode)
