import os
from http.server import HTTPServer, SimpleHTTPRequestHandler

WEB_ROOT = os.path.abspath("./")

class TraversalHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if "?file=" in self.path:
            filename = self.path.split("?file=")[1]
            target_path = os.path.join(WEB_ROOT, filename)
            try:
                with open(target_path, "r") as f:
                    content = f.read()
                self.send_response(200)
                self.end_headers()
                self.wfile.write(content.encode())
                return
            except Exception:
                self.send_response(404)
                self.end_headers()
                self.wfile.write(b"File not found")
                return
        super().do_GET()

if __name__ == '__main__':
    HTTPServer(('0.0.0.0', 8084), TraversalHandler).serve_forever()
