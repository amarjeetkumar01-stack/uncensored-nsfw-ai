import html,re
exec(open('entries.py').read()); exec(open('guides.py').read())
G='./'
motion_css=open(G+'motion.css').read(); typo_css=open(G+'typo.css').read()
motion_js=open(G+'motion.js').read(); typo_js=open(G+'typo.js').read()
e=html.escape
KIND={'model':'Local model','hub':'Model hub','web':'Web generator','ui':'Local UI','llm':'Uncensored LLM'}
MED={'image':'Image','video':'Video','both':'Image + video','text':'Text'}
N=len(E_);nloc=sum(1 for x in E_ if x[1] in('model','ui','llm'));nfree=sum(1 for x in E_ if x[3]=='Free');nvid=sum(1 for x in E_ if x[2] in('video','both'))
TEXTCROP={'card-chroma1-hd.webp':'feat-chroma.webp','card-ltx23.webp':'feat-ltx.webp','card-wan22.webp':'feat-wan.webp'}
NEWURLS={f['link'] for f in HFFEAT}
cards=[]
for i,(n,k,m,t,note,url,img) in enumerate(E_):
    tags=[k,'local' if k in('model','ui','llm') else 'online']
    if m in('image','both'):tags.append('image')
    if m in('video','both'):tags.append('video')
    if t in('Free','Freemium'):tags.append('free')
    host=url.split('//')[1].split('/')[0].replace('www.','')
    img=TEXTCROP.get(img,img)
    if img: vis=f'<div class="media"><img class="mx" data-src="media/{img}" alt="{e(n)} official image" loading="lazy" decoding="async"></div>';cls='thumb has-img'
    else: vis='<div class="ph" aria-hidden="true"></div>';cls='thumb'
    cards.append(f'''<article class="card" data-tags="{' '.join(tags)}" data-q="{e((n+' '+note+' '+KIND[k]+' '+MED[m]+' '+t).lower())}">
<a class="{cls}" href="{e(url)}" target="_blank" rel="noopener nofollow">{vis}<span class="badge">{KIND[k]}</span><span class="n">{i+1:02d}</span></a>
<div class="body"><h3>{e(n)}</h3><p class="best">{e(note)}</p>
<div class="meta">{'<span class="tg t-new">New</span>' if url in NEWURLS else ''}<span class="tg">{MED[m]}</span><span class="tg t-{t.lower()}">{t}</span></div>
<a class="open" href="{e(url)}" target="_blank" rel="noopener nofollow">{e(host)} <svg viewBox="0 0 12 12" width="11" height="11"><path d="M3 9l6-6M4 3h5v5" stroke="currentColor" stroke-width="1.5" fill="none"/></svg></a></div></article>''')
def render_feats(L,first_open=True):
  out=[]
  for k,f in enumerate(L):
    ms=[]
    for im in f['imgs']: ms.append(f'<figure class="gi"><img class="mx" data-src="media/{im}.webp" alt="{e(f["name"])} official sample" loading="lazy" decoding="async"></figure>')
    for v in f.get('vid',()): ms.append(f'<figure class="gi"><video class="mx" muted loop playsinline preload="none" data-poster="media/{v}-poster.webp" data-src="media/{v}.mp4" aria-label="{e(f["name"])} official sample video"></video></figure>')
    if not ms: ms.append('<figure class="gi ph" aria-hidden="true"></figure>')
    ms=ms[:3]
    sets=''.join(f'<div class="kv"><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a,b in f['settings'])
    stp=''.join(f'<li>{e(s)}</li>' for s in f['steps'])
    tips=''.join(f'<li>{e(s)}</li>' for s in f['tips'])
    negb=f'<h4>Negative prompt</h4><div class="code"><button class="cp" type="button">Copy</button><code>{e(f["neg"])}</code></div>' if f['neg'] else ''
    out.append(f'''<article class="feat" id="m-{f['id']}">
<div class="gal g{len(ms)}">{''.join(ms)}</div>
<div class="fbody">
<div class="fhead"><span class="fno">{k+1:02d}</span>{'<span class="fnew">New</span>' if f['id'].startswith('hf-') else ''}<span class="fkind">{e(f['kind'])}</span></div>
<h3>{e(f['name'])}</h3>
<p class="what">{e(f['what'])}</p>
<div class="facts"><div><b>Hardware</b><span>{e(f['vram'])}</span></div><div><b>Use with</b><span>{e(f['ui'])}</span></div><div><b>Download</b><span><a href="{e(f['link'])}" target="_blank" rel="noopener nofollow">{e(f['linklabel'])}</a></span></div></div>
<details{' open' if (k==0 and first_open) else ''}><summary><span>Full guide</span><i aria-hidden="true"></i></summary>
<div class="guide">
<h4>Install and load</h4><ol>{stp}</ol>
<h4>Best settings</h4><dl class="sets">{sets}</dl>
<h4>Sample prompt</h4><div class="code"><button class="cp" type="button">Copy</button><code>{e(f['prompt'])}</code></div>
{negb}
<h4>Tips</h4><ul>{tips}</ul>
</div></details>
</div></article>''')
  return out
feats=render_feats(FEAT);hffeats=render_feats(HFFEAT,False)
def qblock(L): return ''.join(f'''<div class="wq"><h3>{e(n)}</h3><ol>{''.join(f"<li>{e(s)}</li>" for s in st)}</ol><a class="open" href="{e(u)}" target="_blank" rel="noopener nofollow">{e(u.split('//')[1].split('/')[0].replace('www.',''))} <svg viewBox="0 0 12 12" width="11" height="11"><path d="M3 9l6-6M4 3h5v5" stroke="currentColor" stroke-width="1.5" fill="none"/></svg></a></div>''' for n,u,st in L)
webq=qblock(WEB);localq=qblock(LOCALQ)
toc=''.join(f'<a href="#m-{f["id"]}">{e(f["name"])}</a>' for f in FEAT)
hftoc=''.join(f'<a href="#m-{f["id"]}">{e(f["name"])}</a>' for f in HFFEAT)
import sys;sys.path.insert(0,'assets/madeby');import common as AB
ABV=dict(bg='#ffffff',fg='#0d0d0d',mut='#5b5b5b',line='#dcdcda',acc='#0d0d0d',accfg='#fff',font="'Inter Tight',Inter,system-ui,sans-serif",chipbg='#fff')
CSS=open('style2.css').read()+open('type3.css').read()+open('ab3.css').read()
JS=open('ads.js').read()+'\n'+open('app2.js').read().replace('/*MOTION*/',open('split3.js').read()+'/*MOTION*/')
tools=''.join(f'<span class="tool">{t}</span>' for t in ['ComfyUI','Pony V7','Illustrious','Chroma','Wan 2.2','HunyuanVideo','Civitai','Venice'])
page=f'''<!DOCTYPE html>
<html lang="en" class="locked">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Uncensored NSFW AI: {N} image and video tools (18+)</title>
<meta name="description" content="Adults only. {N} uncensored AI image and video models, hubs, web generators and local apps that allow NSFW. Free tiers marked.">
<meta name="rating" content="adult"><meta name="rating" content="RTA-5042-1996-1400-1577-RTA">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#f1f1ef">
<meta name="site-version" content="v14-lang-20261208">
<meta name="539c05c43e9c8ff7c8e6761857147926cab6d6ea" content="539c05c43e9c8ff7c8e6761857147926cab6d6ea" />
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@200;300;400;500;600&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<script>(function(){{var K='nsfwai_lang_v1',S={{en:1,hi:1,es:1,pt:1,fr:1,de:1,ru:1,id:1,ja:1,zh:1}},H={{zh:'zh-Hans'}},l=null;try{{l=localStorage.getItem(K)}}catch(e){{}}
if(!l||!S[l]){{l=null;var a=navigator.languages&&navigator.languages.length?navigator.languages:[navigator.language];for(var i=0;i<a.length;i++){{var b=String(a[i]||'').toLowerCase().split('-')[0];if(S[b]){{l=b;break}}}}}}
l=l||'en';var D=document.documentElement;D.lang=H[l]||l;if(l!=='en')D.classList.add('i18n-wait');setTimeout(function(){{D.classList.remove('i18n-wait')}},2500)}})();</script>
<script>var H=document.documentElement,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;</script>
<style>{motion_css}
{typo_css}
{CSS}</style>
{AB.css(ABV)}
</head>
<body>
<div id="gate" role="dialog" aria-modal="true" aria-labelledby="gt">
 <div class="gbox">
  <div id="g-age">
  <div class="gtop"><div class="g18">18+</div><span class="gby"><img src="/madeby-alannnfx.webp" alt="" width="30" height="30">Made by <b>@alannnfx</b></span><div class="langsw"><button type="button" class="langbtn" aria-haspopup="listbox" aria-expanded="false" aria-label="Language"><svg viewBox="0 0 16 16" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><circle cx="8" cy="8" r="6.3"/><path d="M1.7 8h12.6M8 1.7c1.8 1.8 2.7 3.9 2.7 6.3S9.8 12.5 8 14.3C6.2 12.5 5.3 10.4 5.3 8S6.2 3.5 8 1.7z"/></svg><span class="langcur">EN</span><svg class="langchev" viewBox="0 0 10 6" width="9" height="6" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M1 1l4 4 4-4"/></svg></button><ul class="langmenu" role="listbox" aria-label="Language" hidden></ul></div></div>
  <h2 id="gt">This site contains adult content. Are you 18 or older?</h2>
  <p>It lists AI tools that can make nudity and sexual content. Only enter if you are an adult and it is legal where you live.</p>
  <div class="dob"><label for="dd">Your date of birth</label><div class="row"><select id="dd" aria-label="Day"><option value="">Day</option></select><select id="dm" aria-label="Month"><option value="">Month</option></select><select id="dy" aria-label="Year"><option value="">Year</option></select></div></div>
  <div class="gerr" id="gerr" role="alert"></div>
  <div class="gcred"><b>Credit required</b><p>Using this site in a post? Credit <a href="https://x.com/alannnfx" target="_blank" rel="noopener">@alannnfx</a> (x.com/alannnfx). Posts that use it without credit will be reported.</p></div>
  <div class="gbtn"><button id="enter" type="button">Enter (I am 18+)</button><button id="leave" type="button">Leave</button></div>
  <p class="gsmall">Nothing involving minors, real people without consent or undress apps is listed here. By entering you agree to the <a href="/terms/">Terms and Policy</a>.</p>
  </div>
 </div>
</div>
<div id="site"><div class="shell">
<header class="top"><a class="logo" href="#top">NSFW AI<sup>&reg;</sup></a>
 <nav aria-label="Main"><a href="#hf">New models</a><a href="#list">The list</a><a href="#list" data-jump="image">Image</a><a href="#list" data-jump="video">Video</a><a href="#list" data-jump="local">Local</a><a href="#list" data-jump="online">Online</a><a href="#list" data-jump="llm">LLM</a><a href="#best">Best models</a></nav>
 <div class="langsw"><button type="button" class="langbtn" aria-haspopup="listbox" aria-expanded="false" aria-label="Language"><svg viewBox="0 0 16 16" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><circle cx="8" cy="8" r="6.3"/><path d="M1.7 8h12.6M8 1.7c1.8 1.8 2.7 3.9 2.7 6.3S9.8 12.5 8 14.3C6.2 12.5 5.3 10.4 5.3 8S6.2 3.5 8 1.7z"/></svg><span class="langcur">EN</span><svg class="langchev" viewBox="0 0 10 6" width="9" height="6" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M1 1l4 4 4-4"/></svg></button><ul class="langmenu" role="listbox" aria-label="Language" hidden></ul></div>
 {AB.chip()}
 <a class="tbtn" href="#list">See the list</a>
</header>
<aside id="ad-top" class="ad-slot ad-top" hidden data-ad="top" aria-label="Advertisement"><div class="ad-slot-in"></div></aside>
<section class="hero" id="top">
 <div>
  <p class="eyebrow">18+ only / image and video / free tiers</p>
  <h1><span class="hero-word">Uncensored</span> AI <span class="g">for adult images and video</span></h1>
  <p class="lede">{N} models, hubs, web generators and local apps that let adults make NSFW art. What each one does, and if it is free.</p>
  <div class="btns"><a class="pill p-b" href="#list">See all {N}</a><a class="pill p-o" href="#list" data-jump="free">Only free ones</a></div>
  <p class="note"><span class="chipdot"></span>Checked Dec 1, 2026</p>
 </div>
 <div class="bust" aria-hidden="true"><canvas id="bust"></canvas></div>
</section>
<div class="built"><p>Works with the tools people already use</p><div class="tools">{tools}</div></div>
<section class="band">
 <div class="bandimg"><img data-src="media/band-waves.webp" alt="" decoding="async"></div>
 <div class="bandin">
  <p class="big"><b>{N} tools.</b> <span>{nfree} free.</span> <b>{nvid} make video.</b></p>
  <a class="ghost" href="#list">See the list</a>
  <div class="stats">
   <div class="st"><b>{N}</b><span>Tools in the list</span></div>
   <div class="st"><b>{nloc}</b><span>Run on your own PC</span></div>
   <div class="st"><b>{nvid}</b><span>Can make video</span></div>
   <div class="st"><b>{nfree}</b><span>Fully free</span></div>
  </div>
 </div>
</section>
<section class="bestm hfm" id="hf">
 <div class="bh"><h2>New from Hugging Face <span class="g">fresh 18+ models</span></h2><p>{len(HFFEAT)} new adult image models from Hugging Face. Real samples from each model card, plus a full step by step guide.</p></div>
 <div class="toc">{hftoc}</div>
 <div class="feats">{''.join(hffeats)}</div>
</section>
<section class="bestm" id="best">
 <div class="bh"><h2>Best models <span class="g">and how to use them</span></h2><p>The {len(FEAT)} we would start with. Real samples from each official model page, plus a full step by step guide.</p></div>
 <div class="toc">{toc}</div>
 <div class="feats">{''.join(feats)}</div>
 <div class="webq"><h3 class="wqh">Online, no install <span class="g">in 3 steps</span></h3><div class="wqs">{webq}</div></div>
 <div class="webq"><h3 class="wqh">On your PC <span class="g">quick start</span></h3><div class="wqs">{localq}</div></div>
</section>
<div class="lh" id="list"><h2>The list</h2><p>Every link opened on Dec 1, 2026. Local models are free forever. Online sites change rules, so check their terms.</p></div>
<div class="tools-row">
 <label class="search"><svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="#8a8a8a" stroke-width="1.6"><circle cx="7" cy="7" r="5"/><path d="M11 11l3.5 3.5"/></svg><input id="q" type="search" placeholder="Search {N} tools" aria-label="Search tools"></label>
 <div class="filters" role="toolbar" aria-label="Filter"><button class="f on" data-f="all">All</button><button class="f" data-f="image">Image</button><button class="f" data-f="video">Video</button><button class="f" data-f="local">Local</button><button class="f" data-f="online">Online</button><button class="f" data-f="free">Free</button><button class="f" data-f="llm">LLM</button></div>
 <span class="count" id="cnt">{N} SHOWN</span>
</div>
<div class="grid">{''.join(cards)}</div>
<p class="empty" id="empty">Nothing matches that. Try another word.</p>
<div class="law"><b>Rules for this list.</b> Adults only. Everything here is for fictional adult characters or yourself. No undress or nudify apps, no face swap or deepfakes of real people, nothing involving minors and no piracy. Follow each site's terms and the law where you live.</div>
<footer>
 <div>More free goldmines</div>
 <div class="fl"><a href="https://uncensored-image-ai.pages.dev" target="_blank" rel="noopener">Uncensored image AI</a><a href="https://uncensored-ai-pc.pages.dev" target="_blank" rel="noopener">Uncensored AI on your PC</a><a href="https://free-ai-credits.pages.dev" target="_blank" rel="noopener">Free AI credits</a><a href="https://robotics-goldmine.pages.dev" target="_blank" rel="noopener">Robotics goldmine</a><a href="https://x.com/alannnfx" target="_blank" rel="noopener">@alannnfx on X</a><a href="/terms/">Terms and Policy</a></div>
 <p class="fine">Images are official samples, og images or app screenshots from each project. Not affiliated with any tool listed.</p>
 <p class="fine">Hero: Venus de Milo, Louvre, public domain photo. Waves: Christian Ferrer, CC BY-SA 4.0, Wikimedia Commons.</p>
</footer>
<aside id="ad-sticky" class="ad-slot ad-sticky" hidden data-ad="sticky" aria-label="Advertisement"><button type="button" class="ad-x" id="ad-sticky-x" aria-label="Close ad">Close</button><div class="ad-slot-in"></div></aside>
</div></div>
<script>
{JS.replace('/*MOTION*/',motion_js+chr(10)+typo_js)}
</script>
</body></html>'''

# ---- i18n: wrap translatable text, inject translations and switcher runtime ----
import sys,json
sys.path.insert(0,'i18n')
from wrap import wrap
LANG_CSS=open('i18n/lang.css').read()
I18N_JS=open('i18n/i18n.js').read()
I18N_DATA=json.load(open('i18n/translations.json'))
def add_i18n(h):
    h=wrap(h)
    blob='<style id="lang-css">'+LANG_CSS+'</style>\n'
    h=h.replace('</head>',blob+'</head>',1)
    open('site/i18n-data.js','w').write('window.I18N_DATA='+json.dumps(I18N_DATA,ensure_ascii=False,separators=(',',':'))+';\n')
    js='<script src="/i18n-data.js"></script>\n<script>'+I18N_JS+'</script>\n'
    # runtime goes before the app scripts so it is ready when they run
    h=h.replace('<script>\n/* Ad slots.',js+'<script>\n/* Ad slots.',1) if '<script>\n/* Ad slots.' in h else h.replace('</body>',js+'</body>',1)
    return h

TERMS_LANGSW='<div class="langsw"><button type="button" class="langbtn" aria-haspopup="listbox" aria-expanded="false" aria-label="Language"><svg viewBox="0 0 16 16" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><circle cx="8" cy="8" r="6.3"/><path d="M1.7 8h12.6M8 1.7c1.8 1.8 2.7 3.9 2.7 6.3S9.8 12.5 8 14.3C6.2 12.5 5.3 10.4 5.3 8S6.2 3.5 8 1.7z"/></svg><span class="langcur">EN</span><svg class="langchev" viewBox="0 0 10 6" width="9" height="6" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M1 1l4 4 4-4"/></svg></button><ul class="langmenu" role="listbox" aria-label="Language" hidden></ul></div>'
TERMS_EARLY="<script>(function(){var K='nsfwai_lang_v1',S={en:1,hi:1,es:1,pt:1,fr:1,de:1,ru:1,id:1,ja:1,zh:1},H={zh:'zh-Hans'},l=null;try{l=localStorage.getItem(K)}catch(e){}\nif(!l||!S[l]){l=null;var a=navigator.languages&&navigator.languages.length?navigator.languages:[navigator.language];for(var i=0;i<a.length;i++){var b=String(a[i]||'').toLowerCase().split('-')[0];if(S[b]){l=b;break}}}\nl=l||'en';var D=document.documentElement;D.lang=H[l]||l;if(l!=='en')D.classList.add('i18n-wait');setTimeout(function(){D.classList.remove('i18n-wait')},2500)})();</script>"
_addi18n_base=add_i18n
def add_i18n(h):
    h=_addi18n_base(h)
    if '<div class="top"><a class="bk"' in h and 'class="langsw"' not in h:
        h=h.replace('<a class="abmade "',TERMS_LANGSW+'<a class="abmade "',1)
        h=h.replace('</head>',TERMS_EARLY+'\n</head>',1)
    return h
page=add_i18n(page)
open('site/index.html','w').write(page)
open('site/ads.txt','w').write("""# ads.txt for this site
# After an ad network approves you, replace this file with the official lines they provide.
# The file must be served at https://YOUR-DOMAIN/ads.txt
# Example shape only, do not leave these placeholder values in place:
# example.com, pub-0000000000000000, DIRECT, f08c47fec0942fa0
""")
import os,shutil;os.makedirs('site/terms',exist_ok=True)
open('site/terms/index.html','w').write(add_i18n(AB.terms('NSFW AI','https://uncensored-nsfw-ai.pages.dev',True,dict(ABV,bg='#f1f1ef'))))
shutil.copy('assets/madeby/alannnfx.webp','site/'+AB.PFP)
print(len(page),'em dash' if '\u2014' in page else 'no em dash')
