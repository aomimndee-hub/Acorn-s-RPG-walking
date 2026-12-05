# เซิร์ฟเวอร์ทดสอบในเครื่อง (มี CORS): python serve.py  -> http://localhost:5173/manifest.json
import http.server
class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*"); super().end_headers()
http.server.ThreadingHTTPServer(("", 5173), H).serve_forever()
