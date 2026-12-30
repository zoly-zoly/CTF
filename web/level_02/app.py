import json
from http.server import HTTPServer, BaseHTTPRequestHandler

OBFUSCATED = "urtHDVQllRRRWWVN"

def deobfuscate(s):
    return "".join([chr(ord(c) ^ 0x33) for c in s])

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        uid = int(self.path.split('/')[-1]) if self.path.startswith('/api/v1/record/') else 0
        d = {'record_id': uid, 'data': deobfuscate(OBFUSCATED)} if uid == 42 else {'error': 'unauthorized'}
        self.wfile.write(json.dumps(d).encode())

if __name__ == '__main__':
    HTTPServer(('0.0.0.0', 8082), H).serve_forever()
