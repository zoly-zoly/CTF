import hmac, hashlib, json, base64
from http.server import HTTPServer, BaseHTTPRequestHandler

SECRET = b"weak_static_secret"

def verify_jwt(token):
    try:
        parts = token.split('.')
        if len(parts) != 3: return False, None
        header, payload, sig = parts
        sig_check = base64.urlsafe_b64encode(hmac.new(SECRET, (header + "." + payload).encode(), hashlib.sha256).digest()).rstrip(b'=').decode()
        if sig_check != sig: return False, None
        return True, json.loads(base64.urlsafe_b64decode(payload + "==").decode())
    except:
        return False, None

class JWTHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith('/admin/dashboard'):
            auth = self.headers.get('Authorization', '')
            if auth.startswith('Bearer '):
                valid, claims = verify_jwt(auth.split(' ')[1])
                if valid and claims.get('admin') is True:
                    self.send_response(200)
                    self.end_headers()
                    self.wfile.write(f"Access Granted. Flag: FLAG{web_02_71c02865937f}".encode())
                    return
            self.send_response(403)
            self.end_headers()
            self.wfile.write(b"Forbidden: Admin rights required.")
        else:
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"JWT Gateway Active. Authenticate at /admin/dashboard")

if __name__ == '__main__':
    HTTPServer(('0.0.0.0', 8082), JWTHandler).serve_forever()
