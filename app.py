from flask import Flask, request, jsonify, redirect
from flask_cors import CORS
import yt_dlp
app=Flask(__name__); CORS(app)
@app.route('/')
def home(): return 'FB Video Downloader API chal raha hai'
@app.route('/api/download')
def dl():
    url=request.args.get('url','').strip()
    if 'facebook.com' not in url and 'fb.watch' not in url: return jsonify(error='Facebook video ka sahi link paste karein'),400
    try:
        with yt_dlp.YoutubeDL({'quiet':True,'noplaylist':True}) as y:
            info=y.extract_info(url,download=False)
        fmts=[f for f in info.get('formats',[]) if f.get('url') and f.get('vcodec')!='none']
        fmts.sort(key=lambda f:(f.get('height') or 0))
        return jsonify(title=info.get('title'),thumbnail=info.get('thumbnail'),
          sd=fmts[0]['url'] if fmts else info.get('url'),hd=fmts[-1]['url'] if fmts else info.get('url'))
    except Exception as e: return jsonify(error='Video nahi mili. Sirf public video download hoti hai.'),400
if __name__=='__main__': app.run(host='0.0.0.0',port=10000)
