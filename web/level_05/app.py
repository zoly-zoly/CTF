import hashlib
from http.server import HTTPServer, BaseHTTPRequestHandler

SECRET_SALT = "dynamic_runtime_salt_99"

class DynamicHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith('/api/generate/token'):
            seed = self.path.split('?seed=')[-1] if '?seed=' in self.path else "default"
            digest = hashlib.sha256((seed + SECRET_SALT).encode()).hexdigest()
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(f'{ "seed": "{seed}", "token": "FLAG{web_05_fc112e02c1cf}", "hash": "{digest}" }'.encode())
        else:
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Use /api/generate/token?seed=XYZ")

if __name__ == '__main__':
    HTTPServer(('0.0.0.0', 8085), DynamicHandler).serve_forever()
