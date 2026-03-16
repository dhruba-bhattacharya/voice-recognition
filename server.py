#!/usr/bin/env python3
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent


class PreviewFriendlyHandler(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        translated = super().translate_path(path)
        return translated

    def do_GET(self):
        request_path = self.path.split('?', 1)[0].split('#', 1)[0]
        if request_path in ('/', ''):
            self.path = '/index.html'
            return super().do_GET()

        file_path = (ROOT / request_path.lstrip('/')).resolve()
        if ROOT not in file_path.parents and file_path != ROOT:
            self.send_error(403)
            return

        if file_path.exists() and file_path.is_file():
            return super().do_GET()

        # Preview-friendly fallback: unknown routes should still load the app.
        self.path = '/index.html'
        return super().do_GET()


if __name__ == '__main__':
    server = ThreadingHTTPServer(('0.0.0.0', 4173), PreviewFriendlyHandler)
    print('Trip Splitter running on http://0.0.0.0:4173')
    server.serve_forever()
