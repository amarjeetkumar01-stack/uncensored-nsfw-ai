import json,urllib.request,io
from PIL import Image
S=json.load(open('imgsrc.json'))
P={'hf-moss-1':'axiomofmind__Moss-image-nsfw-uncensored-lora__01','hf-moss-2':'axiomofmind__Moss-image-nsfw-uncensored-lora__02','hf-moss-3':'axiomofmind__Moss-image-nsfw-uncensored-lora__08',
'hf-noctq-1':'Noctaluna__Noct-Q-Uncensored-Qwen-Image-2.1__01','hf-noctq-2':'Noctaluna__Noct-Q-Uncensored-Qwen-Image-2.1__02',
'hf-chatr-1':'chatrlabs__Qwen-Image-2.1-Uncensored-Omni-Quantized__00',
'hf-kreanoct-1':'Noctaluna__Krea2-Noct-Uncensored__00','hf-kreanoct-2':'Noctaluna__Krea2-Noct-Uncensored__03'}
out={}
for k,v in P.items():
  u=S['img/'+v+'.jpg'];b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=120).read()
  im=Image.open(io.BytesIO(b)).convert('RGB')
  if im.width>900: im=im.resize((900,round(im.height*900/im.width)),Image.LANCZOS)
  im.save(f'/workspace/pages-deploy/nsfw-ai/media/{k}.webp','WEBP',quality=80,method=6);out[k]=u
  print(k,im.size,u)
json.dump(out,open('/workspace/nsfw-ai-goldmine/hf-sources.json','w'),indent=1)
