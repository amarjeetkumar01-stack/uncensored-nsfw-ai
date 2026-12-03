import glob,os
from PIL import Image,ImageDraw
os.makedirs('sheets',exist_ok=True)
groups={}
for f in sorted(glob.glob('img/*.jpg')):
  k=os.path.basename(f).rsplit('__',1)[0];groups.setdefault(k,[]).append(f)
for k,fs in groups.items():
  n=len(fs);cols=min(5,n);rows=(n+cols-1)//cols;W=260;H=300
  sh=Image.new('RGB',(cols*W,rows*H),'white');d=ImageDraw.Draw(sh)
  for i,f in enumerate(fs):
    im=Image.open(f);im.thumbnail((W-6,H-24));x=(i%cols)*W;y=(i//cols)*H
    sh.paste(im,(x+3,y+20));d.text((x+4,y+3),os.path.basename(f)[-6:-4],fill='red')
  sh.save(f'sheets/{k}.jpg',quality=80);print(k,n)
