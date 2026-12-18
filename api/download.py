from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import json, yt_dlp
class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        q=parse_qs(urlparse(self.path).query); url=(q.get('url') or [''])[0]
        self.send_response(200); self.send_header('Content-Type','application/json'); self.send_header('Access-Control-Allow-Origin','*'); self.end_headers()
        if 'facebook.com' not in url and 'fb.watch' not in url:
            self.wfile.write(json.dumps({'error':'Facebook video ka sahi link paste karein'}).encode()); return
        try:
            with yt_dlp.YoutubeDL({'quiet':True,'noplaylist':True}) as y: info=y.extract_info(url,download=False)
            fmts=[f for f in info.get('formats',[]) if f.get('url') and f.get('vcodec')!='none']; fmts.sort(key=lambda f:(f.get('height') or 0))
            out={'title':info.get('title'),'thumbnail':info.get('thumbnail'),'sd':fmts[0]['url'] if fmts else info.get('url'),'hd':fmts[-1]['url'] if fmts else info.get('url')}
        except Exception: out={'error':'Video nahi mili. Sirf public video download hoti hai.'}
        self.wfile.write(json.dumps(out).encode())
