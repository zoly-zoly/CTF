import sqlite3, urllib.parse
from http.server import HTTPServer, BaseHTTPRequestHandler

conn = sqlite3.connect(':memory:')
conn.execute('CREATE TABLE users (username TEXT, password TEXT, secret TEXT)')
conn.execute(f"INSERT INTO users VALUES ('admin', 'super_secure_pass_99', 'FLAG{web_03_9ffc32b0b5a2}')")
conn.commit()

class SQLiHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        cl = int(self.headers.get('Content-Length', 0))
        data = urllib.parse.parse_qs(self.rfile.read(cl).decode())
        u = data.get('username', [''])[0]
        p = data.get('password', [''])[0]
        self.send_response(200)
        self.send_header('Content-Type', 'text/html')
        self.end_headers()
        query = f"SELECT secret FROM users WHERE username = '{u}' AND password = '{p}'"
        try:
            cur = conn.cursor()
            cur.execute(query)
            row = cur.fetchone()
            if row:
                self.wfile.write(f"<h1>Authentication Success. Secret: {row[0]}</h1>".encode())
            else:
                self.wfile.write(b"<h1>Authentication Failed</h1>")
        except Exception as e:
            self.wfile.write(f"<h1>Database Error: {e}</h1>".encode())

    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-Type', 'text/html')
        self.end_headers()
        self.wfile.write(b'<form method="POST">User: <input name="username"><br>Pass: <input name="password" type="password"><br><input type="submit" value="Login"></form>')

if __name__ == '__main__':
    HTTPServer(('0.0.0.0', 8083), SQLiHandler).serve_forever()
