/* Language switcher + translations. Static, no dependencies.
   Translatable text nodes are wrapped at build time in <span class="i18n">. */
(function(){
var LANGS=[['en','English','EN'],['hi','हिन्दी','हिं'],['es','Español','ES'],['pt','Português','PT'],['fr','Français','FR'],['de','Deutsch','DE'],['ru','Русский','RU'],['id','Bahasa Indonesia','ID'],['ja','日本語','JA'],['zh','简体中文','中文']];
var HTMLLANG={en:'en',hi:'hi',es:'es',pt:'pt',fr:'fr',de:'de',ru:'ru',id:'id',ja:'ja',zh:'zh-Hans'};
var KEY='nsfwai_lang_v1',D=document.documentElement;
var T=window.I18N_DATA||{};
function supported(c){c=String(c||'').toLowerCase();var b=c.split('-')[0];return LANGS.some(function(l){return l[0]===b})?b:null}
function detect(){var s=null;try{s=localStorage.getItem(KEY)}catch(e){}
  if(s&&supported(s)===s)return s;
  var list=navigator.languages&&navigator.languages.length?navigator.languages:[navigator.language];
  for(var i=0;i<list.length;i++){var b=supported(list[i]);if(b)return b}
  return 'en'}
var cur='en';
function norm(s){return String(s).replace(/\s+/g,' ').trim()}
function t(en,lang){lang=lang||cur;if(lang==='en')return en;var d=T[lang];var v=d&&d[norm(en)];return v||en}
function f(en,vars){var s=t(en);for(var k in vars)s=s.split('{'+k+'}').join(vars[k]);return s}
/* split-word animation wrappers (span.rw > i) inside a unit are flattened before swapping text */
function flatten(el){var rws=el.querySelectorAll('span.rw');if(!rws.length)return false;
  for(var i=0;i<rws.length;i++){var r=rws[i];r.parentNode.replaceChild(document.createTextNode(r.textContent),r)}
  el.normalize();return true}
function resplitAll(units){if(!window.__i18nSplit)return;
  var roots=[];units.forEach(function(u){var r=u.closest('h1,.bh h2,.lh h2,.big,.feat h3,.wqh,.gbox h2');if(r&&roots.indexOf(r)<0)roots.push(r)});
  roots.forEach(function(r){window.__i18nSplit(r)})}
function setText(el,txt){
  /* keep leading/trailing whitespace of the original node */
  var kids=[].slice.call(el.childNodes).filter(function(n){return n.nodeType===3});
  var tn=kids[0];
  if(kids.length>1){for(var i=1;i<kids.length;i++)el.removeChild(kids[i])}
  if(!tn){tn=document.createTextNode('');el.insertBefore(tn,el.firstChild)}
  tn.nodeValue=txt}
function applyUnits(lang){
  var units=[].slice.call(document.querySelectorAll('span.i18n')),changed=[];
  units.forEach(function(u){
    var en=u.getAttribute('data-en');
    if(en===null){en=norm(u.textContent);u.setAttribute('data-en',en);
      var raw=u.textContent;u.setAttribute('data-lead',/^\s/.test(raw)?'1':'');u.setAttribute('data-trail',/\s$/.test(raw)?'1':'')}
    var tr=t(en,lang);
    var want=(u.getAttribute('data-lead')?' ':'')+tr+(u.getAttribute('data-trail')?' ':'');
    if(norm(u.textContent)!==norm(want)){flatten(u);setText(u,want);changed.push(u)}
  });
  if(changed.length)resplitAll(changed);
}
var ATTRS=['placeholder','aria-label','alt','title'];
function applyAttrs(lang){
  ATTRS.forEach(function(a){
    var els=document.querySelectorAll('['+a+']');
    for(var i=0;i<els.length;i++){var el=els[i];if(el.closest('svg')&&a!=='aria-label')continue;
      var dk='data-en-'+a,en=el.getAttribute(dk);
      if(en===null){en=el.getAttribute(a);if(!en)continue;el.setAttribute(dk,en)}
      var m=en.match(/^(.*?)( official image| official sample video| official sample)$/);
      var v;
      if(m&&lang!=='en'){v=m[1]+' '+t(m[2].trim(),lang)}else v=t(en,lang);
      if(el.getAttribute(a)!==v)el.setAttribute(a,v)}
  });
}
function applyTitle(lang){var el=document.querySelector('title');if(!el)return;if(!el.getAttribute('data-en'))el.setAttribute('data-en',norm(el.textContent));el.textContent=t(el.getAttribute('data-en'),lang);
  var md=document.querySelector('meta[name="description"]');if(md){if(!md.getAttribute('data-en'))md.setAttribute('data-en',md.getAttribute('content'));md.setAttribute('content',t(md.getAttribute('data-en'),lang))}}
function applyMonths(lang){var m=document.getElementById('dm');if(!m)return;
  for(var i=0;i<m.options.length;i++){var o=m.options[i];if(!o.value)continue;if(!o.getAttribute('data-en'))o.setAttribute('data-en',o.textContent);o.textContent=t(o.getAttribute('data-en'),lang)}}
function buildMenus(){
  [].slice.call(document.querySelectorAll('.langsw')).forEach(function(sw){
    var menu=sw.querySelector('.langmenu');if(!menu||menu.childNodes.length)return;
    LANGS.forEach(function(l){var li=document.createElement('li');li.setAttribute('role','option');li.setAttribute('data-lang',l[0]);li.setAttribute('tabindex','-1');li.lang=HTMLLANG[l[0]];
      li.innerHTML='<span></span><svg viewBox="0 0 12 12" width="12" height="12" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M2 6.5l2.6 2.6L10 3.5"/></svg>';
      li.firstChild.textContent=l[1];menu.appendChild(li)});
  });
}
function syncUI(){
  var short=(LANGS.filter(function(l){return l[0]===cur})[0]||LANGS[0])[2];
  [].slice.call(document.querySelectorAll('.langsw')).forEach(function(sw){
    sw.querySelector('.langcur').textContent=short;
    var b=sw.querySelector('.langbtn');b.setAttribute('aria-label',t('Language')+': '+short);
    [].slice.call(sw.querySelectorAll('.langmenu li')).forEach(function(li){var on=li.getAttribute('data-lang')===cur;li.setAttribute('aria-selected',on?'true':'false');li.classList.toggle('on',on)});
  });
}
function apply(lang,save){
  cur=lang;D.lang=HTMLLANG[lang]||lang;
  applyUnits(lang);applyAttrs(lang);applyTitle(lang);applyMonths(lang);
  if(save){try{localStorage.setItem(KEY,lang)}catch(e){}}
  syncUI();
  try{document.dispatchEvent(new CustomEvent('i18n',{detail:{lang:lang}}))}catch(e){}
  D.classList.remove('i18n-wait');
}
function closeAll(except){[].slice.call(document.querySelectorAll('.langsw')).forEach(function(sw){if(sw===except)return;sw.querySelector('.langmenu').hidden=true;sw.querySelector('.langbtn').setAttribute('aria-expanded','false')})}
function wire(){
  [].slice.call(document.querySelectorAll('.langsw')).forEach(function(sw){
    var btn=sw.querySelector('.langbtn'),menu=sw.querySelector('.langmenu');
    function open(){closeAll(sw);menu.hidden=false;btn.setAttribute('aria-expanded','true');var on=menu.querySelector('li.on')||menu.querySelector('li');if(on)on.focus()}
    function close(focus){menu.hidden=true;btn.setAttribute('aria-expanded','false');if(focus)btn.focus()}
    btn.addEventListener('click',function(e){e.stopPropagation();if(menu.hidden)open();else close()});
    btn.addEventListener('keydown',function(e){if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();open()}});
    menu.addEventListener('click',function(e){var li=e.target.closest('li');if(!li)return;apply(li.getAttribute('data-lang'),true);close(true)});
    menu.addEventListener('keydown',function(e){var items=[].slice.call(menu.querySelectorAll('li')),i=items.indexOf(document.activeElement);
      if(e.key==='ArrowDown'){e.preventDefault();items[(i+1)%items.length].focus()}
      else if(e.key==='ArrowUp'){e.preventDefault();items[(i-1+items.length)%items.length].focus()}
      else if(e.key==='Enter'||e.key===' '){e.preventDefault();if(i>-1){apply(items[i].getAttribute('data-lang'),true);close(true)}}
      else if(e.key==='Escape'){close(true)}
      else if(e.key==='Tab'){close()}});
  });
  document.addEventListener('click',function(e){if(!e.target.closest('.langsw'))closeAll()});
  document.addEventListener('keydown',function(e){if(e.key==='Escape')closeAll()});
}
window.I18N={t:t,f:f,get lang(){return cur},set:function(l){if(supported(l)===l)apply(l,true)}};
function start(){buildMenus();wire();apply(detect(),false)}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();
})();
