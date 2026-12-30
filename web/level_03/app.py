import sqlite3, urllib.parse, base64
from http.server import HTTPServer, BaseHTTPRequestHandler

conn = sqlite3.connect(':memory:')
conn.execute('CREATE TABLE auth (u TEXT, p TEXT, k TEXT)')
conn.execute("INSERT INTO auth VALUES ('admin', 'pass', 'RkxBR3t3ZWJfMDNfNmIwNmI0ZWVjZmNjfQ==')")

class H(BaseHTTPRequestHandler):
    def do_POST(self):
        cl = int(self.headers.get('Content-Length', 0))
        data = urllib.parse.parse_qs(self.rfile.read(cl).decode())
        cur = conn.cursor()
        cur.execute(f"SELECT k FROM auth WHERE u = '{data.get('user',[''])[0]}' AND p = '{data.get('pass',[''])[0]}'")
        row = cur.fetchone()
        self.send_response(200)
        self.end_headers()
        self.wfile.write(f"Token (Base64): {row[0]}".encode() if row else b'Denied')

if __name__ == '__main__':
    HTTPServer(('0.0.0.0', 8083), H).serve_forever()
