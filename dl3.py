import json,urllib.request,concurrent.futures as cf,os
from PIL import Image,ImageDraw
H={'User-Agent':'Mozilla/5.0'}
out=json.load(open('cand3.json'))
def g(x):
  if os.path.exists(x[0]) and os.path.getsize(x[0])>1000: return 1
  try: open(x[0],'wb').write(urllib.request.urlopen(urllib.request.Request(x[1],headers=H),timeout=30).read());return 1
  except Exception as e: return 0
with cf.ThreadPoolExecutor(10) as ex: print(sum(ex.map(g,out)),len(out))
groups={}
for i,x in enumerate(out): groups.setdefault(x[0].split('/')[1].split('_')[0],[]).append((i,x))
for mid,items in groups.items():
  for s in range(0,len(items),24):
    ch=items[s:s+24];W=170;Hh=230
    sh=Image.new('RGB',(W*6,(Hh+16)*((len(ch)+5)//6)),'white');dr=ImageDraw.Draw(sh)
    for k,(i,x) in enumerate(ch):
      try: im=Image.open(x[0]).convert('RGB')
      except: continue
      im.thumbnail((W,Hh));X=(k%6)*W;Y=(k//6)*(Hh+16);sh.paste(im,(X,Y));dr.text((X+3,Y+Hh+2),f"#{i} L{x[0].split('_L')[1][:-4]}",fill='black')
    sh.save(f'sheets3/{mid}_{s//24}.jpg',quality=80)
print(sorted(os.listdir('sheets3')))
