from http.server import HTTPServer, BaseHTTPRequestHandler
import json

SECRET_DB = {1: "User Profile: Alice", 2: "User Profile: Bob", 42: "Admin Audit Report: Flag location -> FLAG{web_01_87bec70d6f3b}"}

class IDORHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith('/api/user/profile/'):
            try:
                uid = int(self.path.split('/')[-1])
            except ValueError:
                uid = 0
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            data = SECRET_DB.get(uid, "Unauthorized Profile Access")
            self.wfile.write(json.dumps({"status": "success", "data": data}).encode())
        else:
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Use /api/user/profile/<id>")

if __name__ == '__main__':
    HTTPServer(('0.0.0.0', 8081), IDORHandler).serve_forever()
