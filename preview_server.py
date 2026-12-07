from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from functools import partial

class PreviewHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path in ('/', '/index.html'):
            self.path = '/preview.html'
        return super().do_GET()

if __name__ == '__main__':
    handler = partial(PreviewHandler, directory='/home/user/finance-app')
    ThreadingHTTPServer(('0.0.0.0', 8765), handler).serve_forever()
