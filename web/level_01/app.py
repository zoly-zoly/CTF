import base64
from http.server import HTTPServer, BaseHTTPRequestHandler

ENCODED_FLAG = "RkxBR3t3ZWJfMDFfNzgzYTllOTNiZmEzfQ=="

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('X-Session-Token', ENCODED_FLAG)
        self.end_headers()
        self.wfile.write(b"Gateway operational. Inspect response headers.")

if __name__ == '__main__':
    HTTPServer(('0.0.0.0', 8081), H).serve_forever()
