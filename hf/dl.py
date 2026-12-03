import json,glob,os,re,urllib.request,io
from PIL import Image,ImageDraw
os.makedirs('img',exist_ok=True)
out={}
for f in glob.glob('*.json'):
  d=json.load(open(f));m=d['id']
  urls=[]
  for s in d['files']:
    if s.lower().endswith(('.png','.jpg','.jpeg','.webp')): urls.append(f"https://huggingface.co/{m}/resolve/main/{s}")
  for r in d['readme_imgs']:
    if r.startswith('http'): urls.append(r)
    else: urls.append(f"https://huggingface.co/{m}/resolve/main/{r.lstrip('./')}")
  seen=[];[seen.append(u) for u in urls if u not in seen]
  seen=seen[:14]
  for i,u in enumerate(seen):
    fn=f"img/{m.replace('/','__')}__{i:02d}.jpg"
    if os.path.exists(fn): out[fn]=u;continue
    try:
      b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=40).read()
      im=Image.open(io.BytesIO(b));im.seek(0);im=im.convert('RGB');im.thumbnail((640,640));im.save(fn,quality=85);out[fn]=u
    except Exception as ex: print('fail',u,ex)
json.dump(out,open('imgsrc.json','w'),indent=1)
print(len(out))
