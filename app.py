import os
from http.server import BaseHTTPRequestHandler, HTTPServer
HTML = '''<!doctype html><html lang="fi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Kilohintalaskuri — Kahvi Tarjous</title></head><body style="font-family:system-ui;max-width:640px;margin:40px auto;padding:0 16px"><h1>Kilohintalaskuri</h1><p>Laske kahvin kilohinta (€/kg). Esimerkkiarvot alla.</p><label>Hinta (€) <input id="p" type="number" step="0.01" value="5.99"></label><br><label>Paino (g) <input id="g" type="number" value="500"></label><br><label>Pakkauksia <input id="n" type="number" value="1"></label><p><strong id="r"></strong></p><p><a href="https://kahvitarjous.com/kahvin-kilohinta/">Kahvin kilohinta — kahvitarjous.com</a></p><script>function c(){var p=+document.getElementById('p').value,g=+document.getElementById('g').value,n=+document.getElementById('n').value;document.getElementById('r').textContent=(g>0&&n>0)?(p/(g*n/1000)).toFixed(2).replace('.',',')+' €/kg':'—'}document.querySelectorAll('input').forEach(i=>i.addEventListener('input',c));c()</script></body></html>'''
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        b = HTML.encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(b)))
        self.end_headers()
        self.wfile.write(b)
    def log_message(self, *a):
        pass
if __name__ == '__main__':
    HTTPServer(('0.0.0.0', int(os.environ.get('PORT', '8080'))), H).serve_forever()
