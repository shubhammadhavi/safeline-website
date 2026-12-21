from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit,parse_qs
import json, re, mimetypes, base64
from catalogue import products,categories
root=Path(__file__).resolve().parent
preview=root.parent/'preview'
assets=preview if (preview/'img/logo-header.png').is_file() else root.parent/'src'
def render(query):
    slug=parse_qs(query).get('item',[''])[0]
    title=next((p['name'] for p in products if str(p['id'])==slug),'Industrial Electrical Products')
    schema={'@context':'https://schema.org','@type':'ItemList','itemListElement':[{'@type':'ListItem','position':i,'name':p['name'],'url':f'/product.php?item={p["id"]}'} for i,p in enumerate(products,1)]}
    return (root/'page.html').read_text().replace('@title',title).replace('@schema',json.dumps(schema)).replace('@data',json.dumps([categories,products])).replace('@links',''.join(f'<li><a href="?item={p["id"]}">{p["name"]}</a> {", ".join(p["choices"])}</li>' for p in products))
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        u=urlsplit(self.path)
        name=u.path[1:]
        mime='text/html; charset=utf-8'
        if name in ('','product.php','product.html'):
            body=render(u.query).encode()
        else:
            folder=assets if name.startswith('img/') else preview if name.endswith('.html') else root
            path=(folder/name).resolve()
            if not path.is_relative_to(folder) or not path.is_file() or path.suffix not in ['.html','.png','.webp','.svg','.jpg','.css','.js']:
                return self.send_error(404)
            body=path.read_bytes()
            mime=mimetypes.guess_type(name)[0]
        self.send_response(200)
        self.send_header('Content-Type',mime)
        self.send_header('Content-Length',str(len(body)))
        self.send_header('Content-Security-Policy',"default-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; script-src 'self' 'unsafe-inline'; connect-src 'none'; form-action 'none'; frame-src 'none'; object-src 'none'; base-uri 'none'")
        self.send_header('X-Robots-Tag','noindex')
        self.end_headers()
        self.wfile.write(body)
if __name__=='__main__':
    import sys
    def build_static():
        def embed(file):
            mime=mimetypes.guess_type(str(file))[0]
            return 'data:'+mime+';base64,'+base64.b64encode(file.read_bytes()).decode()
        for item in products:
            item['image']=embed(root/'images'/f"{item['id']}.webp")
            if item['photo']:
                item['context']=embed(assets/'img/photos'/f"{item['photo']}.webp")
        html=render('').replace('<link rel="stylesheet" href="style.css">','<style>'+ (root/'style.css').read_text()+'</style>').replace('<script src="app.js"></script>','<script>'+(root/'app.js').read_text()+'</script>')
        for image in ['img/emblem.png','img/logo-header.png','img/emblem-live.svg']:
            html=html.replace(image,embed(assets/image))
        html=html.replace('product.php','product.html')
        html=re.sub(r'href="([a-zA-Z0-9-]+\.html)"',lambda m:m[0] if m[1]=='product.html' else 'href="../preview/'+m[1]+'"',html).replace('href="${cat(p)','href="../preview/${cat(p)')
        html=html.replace('<head>',"""<head><meta http-equiv="Content-Security-Policy" content="connect-src 'none'; form-action 'none'"><meta name="robots" content="noindex">""")
        (root/'product.html').write_text(html)
    if '--static' in sys.argv:
        build_static()
    else:
        import webbrowser
        try:
            server=ThreadingHTTPServer(('127.0.0.1',8765),Handler)
        except OSError as error:
            print(f'Cannot start local server ({error}). Using the offline catalogue.')
            if '--open' in sys.argv:
                build_static()
                webbrowser.open((root/'product.html').as_uri())
            else:
                raise
        else:
            url='http://127.0.0.1:8765/product.php'
            print(f'Safeline Products: {url}  (Ctrl+C to stop)')
            if '--open' in sys.argv:
                webbrowser.open(url)
            with server:
                try:
                    server.serve_forever()
                except KeyboardInterrupt:
                    pass
