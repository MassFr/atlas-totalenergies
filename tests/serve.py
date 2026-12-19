"""Petit serveur qui imite GitHub Pages : docs/ servi sous /atlas-totalenergies/, 404.html sinon."""
import http.server, os, threading
ROOT = '/atlas-totalenergies/'
DOCS = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'docs'))


class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=DOCS, **k)

    def log_message(self, *a):
        pass

    def do_GET(self):
        p = self.path.split('?')[0].split('#')[0]
        rel = p[len(ROOT):] if p.startswith(ROOT) else None
        f = os.path.join(DOCS, rel or '')
        if rel is not None and os.path.isdir(f) and not p.endswith('/'):
            self.send_response(301); self.send_header('Location', p + '/'); self.end_headers(); return
        if rel is not None and os.path.isdir(f): f = os.path.join(f, 'index.html')
        if rel is not None and os.path.isfile(f):
            self.path = '/' + os.path.relpath(f, DOCS); return super().do_GET()
        b = open(os.path.join(DOCS, '404.html'), 'rb').read()
        self.send_response(404); self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)


def start():
    s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), H)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{s.server_address[1]}{ROOT}'
