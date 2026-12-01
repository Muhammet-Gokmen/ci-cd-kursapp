"""Liten HTTP-tjanst for kursen i CI/CD."""

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


HOST = "0.0.0.0"
PORT = 8080


def las_miljo(miljo):
    """Returnerar halsning och version, med standardvarden om de saknas."""
    return miljo.get("HALSNING", "hej"), miljo.get("VERSION", "0.1.0")


def bygg_svar(path, halsning, version):
    """Returnerar status, content-type och kropp for en sokvag."""
    if path == "/halsa":
        return 200, "text/plain; charset=utf-8", b"ok"
    if path == "/":
        kropp = json.dumps(
            {"halsning": halsning, "version": version}
        ).encode("utf-8")
        return 200, "application/json; charset=utf-8", kropp
    return 404, "text/plain; charset=utf-8", b"saknas"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        halsning, version = las_miljo(os.environ)
        status, content_type, kropp = bygg_svar(self.path, halsning, version)
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(kropp)))
        self.end_headers()
        self.wfile.write(kropp)

    def log_message(self, fmt, *args):
        return


def main():
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    server.serve_forever()


if __name__ == "__main__":
    main()
