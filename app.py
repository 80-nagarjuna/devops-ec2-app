from http.server import SimpleHTTPRequestHandler, HTTPServer

class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"CI/CD WORKING")

server = HTTPServer(("0.0.0.0", 80), Handler)
server.serve_forever()
