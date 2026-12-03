import json,urllib.request,concurrent.futures as cf,os,subprocess
from PIL import Image,ImageDraw
H={'User-Agent':'Mozilla/5.0'}
out=[]
for mid in [1330309,2086389,1995784]:
  d=json.load(urllib.request.urlopen(urllib.request.Request(f'https://civitai.com/api/v1/models/{mid}',headers=H)))
  for v in d['modelVersions'][:2]:
    for i in v.get('images',[]):
      vid=i.get('type')=='video' or i['url'].endswith('.mp4')
      u=i['url'].replace('original=true','anim=false,width=480' if vid else 'width=480')
      fn=f"cand4/{mid}_{v['id']}_{i['url'].split('/')[-1].split('.')[0]}_L{i.get('nsfwLevel')}.jpg"
      out.append((fn,u,i['url'],d['name'],v['name'],d['creator']['username'],vid))
json.dump(out,open('cand4.json','w'))
def g(x):
  if os.path.exists(x[0]) and os.path.getsize(x[0])>1000: return 1
  try: open(x[0],'wb').write(urllib.request.urlopen(urllib.request.Request(x[1],headers=H),timeout=30).read());return 1
  except Exception as e: return 0
with cf.ThreadPoolExecutor(10) as ex: print(sum(ex.map(g,out)),len(out))
groups={}
for i,x in enumerate(out): groups.setdefault(x[0].split('/')[1].split('_')[0],[]).append((i,x))
for mid,items in groups.items():
  ch=items[:30];W=170;Hh=230
  sh=Image.new('RGB',(W*6,(Hh+16)*((len(ch)+5)//6)),'white');dr=ImageDraw.Draw(sh)
  for k,(i,x) in enumerate(ch):
    try: im=Image.open(x[0]).convert('RGB')
    except Exception as e: dr.text(((k%6)*W+3,(k//6)*(Hh+16)+20),'ERR',fill='red');continue
    im.thumbnail((W,Hh));X=(k%6)*W;Y=(k//6)*(Hh+16);sh.paste(im,(X,Y));dr.text((X+3,Y+Hh+2),f"#{i} L{x[0].split('_L')[1][:-4]}{' V' if x[6] else ''}",fill='black')
  sh.save(f'sheets3/c4_{mid}.jpg',quality=80)
