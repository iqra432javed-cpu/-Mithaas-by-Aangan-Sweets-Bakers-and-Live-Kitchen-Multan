from PIL import Image; import base64,re,io,glob
U='/mnt/user-data/uploads/'
def src(k): return glob.glob(U+('*image.png' if k=='logo' else f'Screenshot*_{k}.png'))[0]
def webp(n):
    o=io.BytesIO(); Image.open(f'img/{n}.jpg').save(o,'WEBP',quality=78,method=6); return o.getvalue()
h=open('template.html').read()
h=re.sub(r'\{\{(\w+)\}\}',lambda m:'data:image/webp;base64,'+base64.b64encode(webp(m[1])).decode(),h)
open('/mnt/user-data/outputs/mithaas.html','w').write(h)
