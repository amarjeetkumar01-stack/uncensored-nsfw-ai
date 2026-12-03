import json,urllib.request,re,sys
C=sys.argv[1:]
for m in C:
  try:
    info=json.load(urllib.request.urlopen(f"https://huggingface.co/api/models/{m}"))
  except Exception as ex: print(m,'ERR',ex);continue
  sib=[s['rfilename'] for s in info.get('siblings',[])]
  imgs=[s for s in sib if re.search(r'\.(png|jpe?g|webp|gif|mp4)$',s,re.I)]
  try: rd=urllib.request.urlopen(f"https://huggingface.co/{m}/raw/main/README.md").read().decode('utf8','ignore')
  except Exception: rd=''
  rimgs=re.findall(r'(?:!\[[^\]]*\]\(|src=["\']|url:\s*)([^)"\'\s]+\.(?:png|jpe?g|webp|gif))',rd,re.I)
  json.dump({'id':m,'likes':info.get('likes'),'dl':info.get('downloads'),'created':info.get('createdAt'),'tags':info.get('tags'),'license':info.get('cardData',{}).get('license') if info.get('cardData') else None,'base':info.get('cardData',{}).get('base_model') if info.get('cardData') else None,'files':imgs,'readme_imgs':rimgs,'gated':info.get('gated')},open(m.replace('/','__')+'.json','w'))
  open(m.replace('/','__')+'.md','w').write(rd)
  print(m,info.get('likes'),'gated',info.get('gated'),'files',len(imgs),'readme',len(rimgs),'base',(info.get('cardData') or {}).get('base_model'))
