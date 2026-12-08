(function(){
var still=RM;
window.__i18nSplit=function(el){split(el,0)};
function split(el,base){var k=0;var walk=function(n){[].slice.call(n.childNodes).forEach(function(c){
 if(c.nodeType===3){var parts=c.textContent.split(/(\s+)/),f=document.createDocumentFragment();parts.forEach(function(p){if(!p)return;if(/^\s+$/.test(p)){f.appendChild(document.createTextNode(p));return}var w=document.createElement('span');w.className='rw';var i=document.createElement('i');i.textContent=p;i.style.setProperty('--w',k++);w.appendChild(i);f.appendChild(w)});c.parentNode.replaceChild(f,c)}
 else if(c.nodeType===1&&!c.classList.contains('selbox')&&!(c.tagName&&c.tagName.toLowerCase()==='svg'&&c.classList.contains('cur')))walk(c)})};walk(el);if(base)el.style.setProperty('--wd',base+'ms')}
function watch(el){if(still||!('IntersectionObserver' in window)){el.classList.add('rv-on');return}var o=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('rv-on');o.unobserve(e.target)}})},{threshold:.15,rootMargin:'0px 0px -6% 0px'});o.observe(el)}
var h1=document.querySelector('h1');if(h1){split(h1,180);watch(h1)}
document.querySelectorAll('.bh h2,.lh h2,.big,.feat h3,.wqh,.gbox h2').forEach(function(el){split(el,0);watch(el)});
document.querySelectorAll('.what,.facts,.bh p,.lh p,.toc,.ghost,.stats,.law').forEach(function(el,i){el.classList.add('fade-up');el.style.setProperty('--fd',(el.classList.contains('facts')?120:60)+'ms');watch(el)});
})();
