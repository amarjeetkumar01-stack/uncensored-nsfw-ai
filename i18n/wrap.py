# Build-time: wrap translatable text nodes in <span class="i18n"> so the runtime
# switcher can swap them, even after the word-split animation rewrites headings.
import re, html as H
TAG = re.compile(r'<!--.*?-->|<![^>]*>|<\?.*?\?>|</?([a-zA-Z][\w:-]*)((?:"[^"]*"|\'[^\']*\'|[^>"\'])*)>', re.S)
VOID = {'img','br','meta','link','input','hr','source','area','base','col','embed','wbr'}
SKIP_TAGS = {'script','style','code','svg','noscript','textarea','option:keep'}
# ancestor path rules (checked on the "tag.class" path of the text node's parent)
SKIP_PATH = [
    r'\.langcur$', r'\.langmenu',
    r'(^|> )code( |$)', r'\.toc > a$', r'\.tools > span\.tool$', r'article\.card > div\.body > h3$',
    r'article\.feat > div\.fbody > h3$', r'div\.wq > h3$', r'a\.open$', r'a\.logo$', r'sup$',
    r'div\.fl > a$', r'span\.n$', r'span\.fno$', r'div\.g18$', r'title$',
]
def _path(stack):
    out=[]
    for tag,attrs in stack:
        m=re.search(r'class="([^"]*)"',attrs or '')
        c=m.group(1).split(' ')[0] if m else ''
        out.append(tag+('.'+c if c else ''))
    return ' > '.join(out)
def norm(t):
    return re.sub(r'\s+',' ',H.unescape(t)).strip()
KEEP = {'AI','NSFW AI','LLM','18+'}
def translatable(text, path, stack):
    if any(t in ('script','style','code','svg','noscript') for t,_ in stack): return False
    n=norm(text)
    if not n or n in KEEP: return False
    if re.fullmatch(r'@[\w]+', n): return False
    if not re.search(r'[A-Za-z]', n): return False
    if re.search(r'\.(safetensors|gguf|json|pt)\b', n) and len(n.split())<=3: return False
    if re.match(r'^[\w.-]+\.(com|ai|co|site|studio|video|art)(/\S*)?$', n): return False
    for r in SKIP_PATH:
        if re.search(r, path): return False
    return True
def wrap(src, collect=None):
    out=[]; pos=0; stack=[]
    skip_until=None
    for m in TAG.finditer(src):
        text=src[pos:m.start()]
        if text:
            path=_path(stack)
            if translatable(text, path, stack):
                lead=text[:len(text)-len(text.lstrip())]; trail=text[len(text.rstrip()):]
                core=text.strip()
                key=norm(core)
                if collect is not None: collect.append(key)
                out.append(lead+'<span class="i18n">'+core+'</span>'+trail)
            else:
                out.append(text)
        tag=m.group(0); out.append(tag)
        name=(m.group(1) or '').lower()
        if name and not tag.startswith('<!'):
            if tag.startswith('</'):
                for i in range(len(stack)-1,-1,-1):
                    if stack[i][0]==name: del stack[i:]; break
            elif name not in VOID and not tag.endswith('/>'):
                stack.append((name,m.group(2) or ''))
        pos=m.end()
    out.append(src[pos:])
    return ''.join(out)
