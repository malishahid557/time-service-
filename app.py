from http.server import BaseHTTPRequestHandler, HTTPServer
from datetime import datetime

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        message = f"Service is running. Time: {datetime.now()}      Go Fuck YourSelf"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(message.encode())

HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
