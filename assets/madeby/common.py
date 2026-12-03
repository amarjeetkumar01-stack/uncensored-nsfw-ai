# Shared "made by" chip, credit popup and terms page for Alan's sites. Idempotent.
import html
X='https://x.com/alannnfx'
PFP='madeby-alannnfx.webp'
def chip(cls=''):
    return (f'<a class="abmade {cls}" href="{X}" target="_blank" rel="noopener" aria-label="Made by @alannnfx on X">'
            f'<img src="/{PFP}" width="26" height="26" alt="" decoding="async">'
            f'<span class="abt"><small>Made by</small><b>@alannnfx</b></span></a>')
def css(v):
    # v: dict bg fg mut line acc accfg font chipbg
    return f'''<style id="ab-css">
:root{{--ab-bg:{v['bg']};--ab-fg:{v['fg']};--ab-mut:{v['mut']};--ab-line:{v['line']};--ab-acc:{v['acc']};--ab-accfg:{v['accfg']};--ab-font:{v['font']};--ab-chipbg:{v.get('chipbg','transparent')}}}
.abmade{{display:inline-flex;align-items:center;gap:8px;padding:3px 11px 3px 3px;border:1px solid var(--ab-line);border-radius:999px;text-decoration:none!important;color:var(--ab-fg)!important;background:var(--ab-chipbg);font:500 12px/1.05 var(--ab-font);white-space:nowrap;flex:none;transition:border-color .2s,transform .2s}}
.abmade:hover{{border-color:var(--ab-fg);transform:translateY(-1px)}}
.abmade img{{width:26px;height:26px;border-radius:50%;display:block;object-fit:cover;flex:none}}
.abmade .abt{{display:flex;flex-direction:column;gap:2px;text-align:left}}
.abmade small{{display:block;font-size:9px;letter-spacing:.09em;text-transform:uppercase;opacity:.62;font-weight:500}}
.abmade b{{font-weight:600;font-size:12.5px;letter-spacing:0}}
#abpop{{position:fixed;inset:0;z-index:2147483000;display:none;align-items:center;justify-content:center;padding:18px;background:rgba(0,0,0,.72);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px)}}
html.abpop-on #abpop{{display:flex}}html.abpop-on,html.abpop-on body{{overflow:hidden!important}}
#abpop .abbox{{width:100%;max-width:440px;max-height:calc(100vh - 36px);overflow:auto;background:var(--ab-bg);color:var(--ab-fg);border:1px solid var(--ab-line);border-radius:18px;padding:24px 22px 20px;font:400 14px/1.5 var(--ab-font);box-shadow:0 30px 80px rgba(0,0,0,.45);text-align:left}}
#abpop .abby{{display:flex;align-items:center;gap:10px;margin-bottom:16px}}
#abpop .abby img{{width:40px;height:40px;border-radius:50%;object-fit:cover}}
#abpop .abby span{{display:flex;flex-direction:column;font-size:12px;color:var(--ab-mut)}}#abpop .abby b{{color:var(--ab-fg);font-size:14px;font-weight:600}}
#abpop h2{{margin:0 0 6px;font:600 21px/1.2 var(--ab-font);letter-spacing:-.01em;color:var(--ab-fg)}}
#abpop p{{margin:0 0 12px;color:var(--ab-mut)}}
#abpop .ab18{{display:inline-block;border:1.5px solid var(--ab-fg);border-radius:6px;padding:1px 7px;font-weight:700;font-size:12px;margin-bottom:10px;color:var(--ab-fg)}}
#abpop .abcred{{border:1px solid var(--ab-line);border-radius:12px;padding:12px 14px;margin:12px 0 16px}}
#abpop .abcred b{{display:block;color:var(--ab-fg);font-size:13px;margin-bottom:3px}}
#abpop .abcred p{{margin:0;font-size:13px}}#abpop a{{color:var(--ab-fg);text-decoration:underline;text-underline-offset:3px}}
#abpop .abbtns{{display:flex;gap:10px;flex-wrap:wrap}}
#abpop button{{flex:1 1 150px;min-height:44px;border-radius:999px;border:1px solid var(--ab-fg);font:600 14px/1 var(--ab-font);cursor:pointer;padding:0 16px}}
#abpop .abyes{{background:var(--ab-acc);color:var(--ab-accfg);border-color:var(--ab-acc)}}#abpop .abno{{background:transparent;color:var(--ab-fg)}}
#abpop .abfine{{margin:12px 0 0;font-size:11.5px}}
</style>'''
CREDIT=('Using this site in a post? Credit <a href="https://x.com/alannnfx" target="_blank" rel="noopener">@alannnfx</a> '
        '(x.com/alannnfx). Posts that use it without credit will be reported.')
def popup(age, site):
    if age:
        head=('<span class="ab18">18+</span><h2 id="abt">Adults only. Are you 18 or older?</h2>'
              f'<p>{html.escape(site)} lists uncensored AI tools. Only enter if you are 18 or older and it is legal where you live.</p>')
        btns='<button class="abyes" type="button" id="abyes">Enter (I am 18+)</button><button class="abno" type="button" id="abno">Leave</button>'
    else:
        head=f'<h2 id="abt">Before you use {html.escape(site)}</h2><p>This list is free to use and share.</p>'
        btns='<button class="abyes" type="button" id="abyes">Got it, I will credit</button>'
    return (f'<div id="abpop" role="dialog" aria-modal="true" aria-labelledby="abt"><div class="abbox">'
            f'<div class="abby"><img src="/{PFP}" alt=""><span><b>@alannnfx</b>made this site</span></div>'
            f'{head}<div class="abcred"><b>Credit required</b><p>{CREDIT}</p></div>'
            f'<div class="abbtns">{btns}</div>'
            f'<p class="abfine">By continuing you agree to the <a href="/terms/">Terms and Policy</a>.</p></div></div>')
JS='''<script id="ab-js">(function(){var K='alan_credit_ok_v1',D=document.documentElement,ok=false;try{ok=localStorage.getItem(K)==='1'}catch(e){}
if(/[?&]static/.test(location.search))ok=true;
if(!ok){D.classList.add('abpop-on')}
function done(){try{localStorage.setItem(K,'1')}catch(e){}D.classList.remove('abpop-on')}
var y=document.getElementById('abyes'),n=document.getElementById('abno');if(y)y.addEventListener('click',done);if(n)n.addEventListener('click',function(){location.replace('https://www.google.com')});})();</script>'''
def terms(site, url, age, v, back='/'):
    e=html.escape
    agep=('<h2>1. Adults only</h2><p>This site is for adults 18 and over. It lists AI tools that can make nudity and sexual content. If you are under 18, or this content is not legal where you live, leave now.</p>'
          if age else
          '<h2>1. Who can use it</h2><p>This site is a free list that anyone can read and share.</p>')
    lawp=('<p>Do not use any listed tool to make content involving minors, of real people without their consent, or to undress, face swap or deepfake anyone. Follow the law where you live and each tool\'s own terms.</p>'
          if age else '<p>Follow the law where you live and each tool\'s own terms.</p>')
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Terms and Policy | {e(site)}</title><meta name="robots" content="noindex"><meta name="description" content="Terms and Policy for {e(site)}.">
<style>:root{{color-scheme:{'dark' if v.get('dark') else 'light'}}}*{{box-sizing:border-box}}body{{margin:0;background:{v['bg']};color:{v['fg']};font:400 16px/1.65 {v['font']};-webkit-font-smoothing:antialiased}}
.w{{max-width:720px;margin:0 auto;padding:28px 20px 80px}}.top{{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:56px;flex-wrap:wrap}}
.top>a.bk{{color:{v['fg']};text-decoration:none;font-weight:600;font-size:14px}}
h1{{font-size:clamp(36px,7vw,56px);line-height:1.02;letter-spacing:-.03em;margin:0 0 10px;font-weight:600}}.up{{color:{v['mut']};font-size:14px;margin:0 0 40px}}
h2{{font-size:19px;margin:34px 0 6px;letter-spacing:-.01em;font-weight:600}}p{{margin:0 0 10px;color:{v['mut']}}}p b{{color:{v['fg']}}}a{{color:{v['fg']}}}
.box{{border:1px solid {v['line']};border-radius:14px;padding:16px 18px;margin:28px 0}}.box p{{margin:0}}
footer{{margin-top:56px;padding-top:20px;border-top:1px solid {v['line']};font-size:13px;color:{v['mut']}}}
{css(v).replace('<style id="ab-css">','').replace('</style>','')}</style></head><body><div class="w">
<div class="top"><a class="bk" href="{back}">&larr; Back to {e(site)}</a>{chip()}</div>
<h1>Terms and Policy</h1><p class="up">{e(site)} ({e(url)}). Last updated Dec 1, 2026.</p>
<div class="box"><p><b>Short version.</b> {'18+ only. ' if age else ''}Free to use. If you use this site in a post or any content, credit <a href="https://x.com/alannnfx" target="_blank" rel="noopener">@alannnfx</a>. Uncredited use gets reported.</p></div>
{agep}
<h2>2. Credit is required</h2><p>You are welcome to share this site. If you use it, its list, its screenshots or its text in a post, video, thread, newsletter or any other content, you must credit <b>@alannnfx</b> and link to <a href="https://x.com/alannnfx" target="_blank" rel="noopener">https://x.com/alannnfx</a>.</p>
<h2>3. Uncredited use gets reported</h2><p>Posts and content that use this site without credit will be reported to the platform they are posted on.</p>
<h2>4. Links go to third-party sites</h2><p>Every tool listed here is made and run by someone else. Links open third-party sites with their own terms, prices and privacy rules. This site does not control them, is not affiliated with them and is not paid to list them.</p>
<h2>5. No liability</h2><p>This site is provided as is, for information only, with no warranty. Models, offers and rules change often, so check each site before you use it. The owner of this site is not liable for anything that happens from using this site or any linked site, including any content you make.</p>
<h2>6. Use it within the law</h2>{lawp}
<h2>7. Privacy</h2><p>There are no accounts here. Your answer to the first-visit popup is saved only in your own browser (localStorage).</p>
<h2>8. Contact</h2><p>Questions or credit issues: <a href="https://x.com/alannnfx" target="_blank" rel="noopener">@alannnfx on X</a>.</p>
<footer>Made by <a href="https://x.com/alannnfx" target="_blank" rel="noopener">@alannnfx</a></footer>
</div></body></html>'''
