from http.server import BaseHTTPRequestHandler, HTTPServer

HEADERS = {
    "Content-Type": "text/html; charset=utf-8",
    "X-Frame-Options": "DENY",
    "X-Content-Type-Options": "nosniff",
    "Content-Security-Policy": "default-src 'none'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'",
    "Cache-Control": "no-store",
    "Permissions-Policy": "camera=(), microphone=(), geolocation=()",
    "Cross-Origin-Embedder-Policy": "require-corp",
    "Cross-Origin-Opener-Policy": "same-origin",
    "Cross-Origin-Resource-Policy": "same-origin",
}

class App(BaseHTTPRequestHandler):
    def version_string(self):
        return "app"

    def do_GET(self):
        self.send_response(200)
        for nome, valor in HEADERS.items():
            self.send_header(nome, valor)
        self.end_headers()
        self.wfile.write(b"<h1>Pratica DAST</h1>")

HTTPServer(("127.0.0.1", 8000), App).serve_forever()
