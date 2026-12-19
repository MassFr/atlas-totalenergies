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
for v in 'A':
    home=open(f'src/home{v}.js',encoding='utf-8').read()+('\n'+open('src/globe.js',encoding='utf-8').read() if v=='A' else '')
    app=core.replace('/*__HOME__*/',home)
    vcss=open(f'src/{v}.css',encoding='utf-8').read()
    head='\n'.join([f'<title>{NAMES[v]}</title>']+meta)
    head=head.replace('content="TotalEnergies — Projets et activités"','content="Atlas des projets TotalEnergies"').replace('content="Projets en énergie — portfolio non officiel"','content="Atlas des projets — site personnel non officiel"')
    html=f'''<!DOCTYPE html>
<html lang="fr">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
{head}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{FONTS[v]}&display=swap">
<style>
{base_css}
{fix_css}
{vcss}
{TE_CSS}
</style>
<a class="sr" href="#main" onclick="document.getElementById('main').focus();return false">Aller au contenu</a>
{svg}
<header class="top"><div class="wrap in"><a class="brand" href="#accueil"><i aria-hidden="true"></i><span id="brand"></span></a><nav class="main" id="nav" aria-label="Navigation"></nav><div class="tools"><button id="bl"></button><button id="bt"></button></div></div></header>
<main id="main" tabindex="-1"></main>
<footer><div class="wrap"><span id="ft"></span><span>massimofeltrin13@gmail.com</span></div></footer>
<script>
{data}
{scenes}
{app}
</script>
'''
    open('docs/index.html','w',encoding='utf-8').write(re.sub(r'<title>[^<]*</title>','<title>Atlas des projets TotalEnergies</title>',html,count=1))
    print(v,len(html))

# --- SEO : canonical, og:url, contenu sans JavaScript ---
import re as _re, json as _json, subprocess as _sp
_CAN='https://massfr.github.io/atlas-totalenergies/'
_names=_json.loads(_sp.run(['node','-e',"const P=require('./data/pdata.js');console.log(JSON.stringify(P.map(p=>[p.name,(p.co&&p.co.fr)||p.co,(p.hl&&p.hl.fr)||''])))"],capture_output=True,text=True).stdout)
_esc=lambda s:str(s).replace('&','&amp;').replace('<','&lt;')
_ns='<noscript><div class="wrap" style="padding:24px 16px"><h1>Atlas des projets TotalEnergies</h1><p>Site personnel et non officiel : '+str(len(_names))+' projets de TotalEnergies expliqués d’après le Document d’enregistrement universel 2025 et le rapport Sustainability &amp; Climate 2026. Activez JavaScript pour la carte interactive et les fiches.</p><ul>'+''.join(f'<li><strong>{_esc(n)}</strong> ({_esc(c)}) : {_esc(h)}</li>' for n,c,h in _names)+'</ul></div></noscript>'
f='docs/index.html';_h=open(f,encoding='utf-8').read()
if 'rel="canonical"' not in _h:
    _h=_h.replace('<meta name="author"',f'<link rel="canonical" href="{_CAN}">\n<meta property="og:url" content="{_CAN}">\n<meta name="author"',1)
    _og=_CAN+'og-image.jpg'
    _h=_h.replace('<meta name="author"',f'<meta property="og:image" content="{_og}">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta property="og:image:alt" content="Atlas des projets TotalEnergies : carte en courbes de niveau et titre Comprendre TotalEnergies à travers 58 projets">\n<meta name="twitter:image" content="{_og}">\n<meta name="author"',1)
    _h=_h.replace('<meta name="twitter:card" content="summary">','<meta name="twitter:card" content="summary_large_image">',1)
_h=_h.replace('<main id="main" tabindex="-1"></main>','<main id="main" tabindex="-1">'+_ns+'</main>',1)
open(f,'w',encoding='utf-8').write(_h); print('seo post ok',len(_names))
# photos du rapport plus utilisées : on retire les données
_h=open(f,encoding='utf-8').read();_i=_h.find('const IMGS=')
if _i>=0:
    _j=_h.find('\n',_i);_h=_h[:_i]+'const IMGS={};'+_h[_j:];open(f,'w',encoding='utf-8').write(_h);print('IMGS retiré')
