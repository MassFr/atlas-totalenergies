"""Pré-rendu : une page HTML statique par adresse (FR et EN), sitemap.xml, robots.txt et og-image.jpg.

Lancé par build.py. Sert docs/ sous /atlas-totalenergies/ comme GitHub Pages,
ouvre chaque adresse dans Chromium et enregistre la page rendue.
"""
import asyncio, datetime, functools, http.server, json, os, subprocess, threading
from playwright.async_api import async_playwright

ROOT = '/atlas-totalenergies/'
SITE = 'https://massfr.github.io'
DOCS = os.path.abspath('docs')
SHELL = open(os.path.join(DOCS, 'index.html'), encoding='utf-8').read()
SL = {'fr': {'projets': 'projets', 'donnees': 'donnees', 'demarche': 'demarche'},
      'en': {'projets': 'projects', 'donnees': 'data', 'demarche': 'approach'}}


class H(http.server.SimpleHTTPRequestHandler):
    """Comme GitHub Pages : fichiers de docs/ sous ROOT, sinon la coquille de départ."""
    def __init__(self, *a, **k):
        super().__init__(*a, directory=DOCS, **k)

    def log_message(self, *a):
        pass

    def do_GET(self):
        p = self.path.split('?')[0]
        if not p.startswith(ROOT):
            self.send_error(404); return
        rel = p[len(ROOT):]
        f = os.path.join(DOCS, rel)
        if rel.startswith('assets/') or (os.path.isfile(f) and not f.endswith('.html')):
            self.path = '/' + rel; return super().do_GET()
        b = SHELL.encode()
        self.send_response(200); self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)


def path(r, l):
    b = ROOT + ('en/' if l == 'en' else '')
    if r == 'accueil': return b
    if r in SL[l]: return b + SL[l][r] + '/'
    return b + SL[l]['projets'] + '/' + r + '/'


SNAP = r"""()=>{const c=document.documentElement.cloneNode(true);
const sp=c.querySelector('#sprite');sp&&sp.remove();
c.querySelector('#main').innerHTML=window.__SSR;
['scr','hid','notr','hdn'].forEach(k=>c.classList.remove(k));if(!c.className)c.removeAttribute('class');c.removeAttribute('data-theme');
c.querySelectorAll('body > *:not(a.sr,header,main,footer)').forEach(e=>e.remove());
return '<!DOCTYPE html>\n'+c.outerHTML}"""


async def main():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), H)
    port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f'http://127.0.0.1:{port}'
    ids = json.loads(subprocess.run(['node', '-e', "console.log(JSON.stringify(require('./data/pdata.js').map(p=>p.id)))"],
                                    capture_output=True, text=True, check=True).stdout)
    routes = ['accueil', 'projets', 'donnees', 'demarche'] + ids
    errs = []
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 1280, 'height': 900}, locale='fr-FR', reduced_motion='reduce')
        pg.on('pageerror', lambda e: errs.append(str(e)))
        n = 0
        for l in ('fr', 'en'):
            for r in routes:
                u = path(r, l)
                await pg.goto(base + u)
                await pg.wait_for_function('window.__SSR')
                html = await pg.evaluate(SNAP)
                out = os.path.join(DOCS, u[len(ROOT):], 'index.html')
                os.makedirs(os.path.dirname(out), exist_ok=True)
                open(out, 'w', encoding='utf-8').write(html); n += 1
        await pg.goto(base + ROOT + 'page-introuvable/'); await pg.wait_for_function('window.__SSR')
        open(os.path.join(DOCS, '404.html'), 'w', encoding='utf-8').write(await pg.evaluate(SNAP))
        # image de partage 1200 x 630
        og = await b.new_page(viewport={'width': 1200, 'height': 630}, locale='fr-FR', device_scale_factor=1)
        await og.goto(base + ROOT); await og.wait_for_timeout(2500)
        await og.screenshot(path=os.path.join(DOCS, 'og-image.jpg'), type='jpeg', quality=85)
        await b.close()
    srv.shutdown()
    # sitemap avec versions FR/EN liées
    day = datetime.date.today().isoformat()
    urls = []
    for r in routes:
        for l in ('fr', 'en'):
            alt = ''.join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{SITE}{path(r, "fr" if h == "x-default" else h)}"/>'
                          for h in ('fr', 'en', 'x-default'))
            urls.append(f'<url><loc>{SITE}{path(r, l)}</loc><lastmod>{day}</lastmod>{alt}</url>')
    open(os.path.join(DOCS, 'sitemap.xml'), 'w', encoding='utf-8').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(urls) + '\n</urlset>\n')
    open(os.path.join(DOCS, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}{ROOT}sitemap.xml\n')
    print('pages', n, '+ 404 · sitemap', len(urls), 'adresses')
    if errs:
        print('ERREURS JS', errs[:5]); raise SystemExit(1)


asyncio.run(main())
