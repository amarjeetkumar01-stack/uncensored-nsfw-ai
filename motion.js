// ===== v3 motion =====
(function(){
var still=H.classList.contains('static')||RM;
var fine=window.matchMedia&&matchMedia('(hover:hover) and (pointer:fine)').matches;
// headline: split words (text unchanged) and stagger
var h1=document.querySelector('h1');
// cards reveal on scroll with column stagger
var cs=[].slice.call(document.querySelectorAll('.card'));
function markOk(c){c.addEventListener('transitionend',function f(e){if(e.propertyName==='opacity'){c.classList.add('inok');c.removeEventListener('transitionend',f)}})}
if(still||!('IntersectionObserver' in window)){cs.forEach(function(c){c.classList.add('on','inok')})}
else{var cio=new IntersectionObserver(function(es){var n=0;es.forEach(function(e){if(e.isIntersecting){var c=e.target;c.style.setProperty('--d',(n++%3)*90+'ms');markOk(c);c.classList.add('on');cio.unobserve(c)}})},{threshold:.08,rootMargin:'0px 0px -40px 0px'});cs.forEach(function(c){cio.observe(c)})}
// tilt
if(fine&&!still)cs.forEach(function(c){c.addEventListener('pointermove',function(e){var r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.setProperty('--ry',(x*6).toFixed(2)+'deg');c.style.setProperty('--rx',(-y*6).toFixed(2)+'deg')});c.addEventListener('pointerleave',function(){c.style.setProperty('--ry','0deg');c.style.setProperty('--rx','0deg')})});
// magnetic buttons
if(fine&&!still)document.querySelectorAll('.pill,.open').forEach(function(b){if(b.tagName==='SPAN')return;b.classList.add('mag');b.addEventListener('pointermove',function(e){var r=b.getBoundingClientRect(),x=e.clientX-r.left-r.width/2,y=e.clientY-r.top-r.height/2;b.style.setProperty('--mx2',(x*.22).toFixed(1)+'px');b.style.setProperty('--my2',(y*.3).toFixed(1)+'px')});b.addEventListener('pointerleave',function(){b.style.setProperty('--mx2','0px');b.style.setProperty('--my2','0px')})});
// vortex parallax (scroll + pointer), transform only
var vx=document.querySelector('.vortex');
if(vx&&!still){var sy=0,px=0,py=0,tk=false;function upd(){tk=false;vx.style.transform='translate3d('+px.toFixed(1)+'px,'+(sy*.16+py).toFixed(1)+'px,0)'}
function req(){if(!tk){tk=true;requestAnimationFrame(upd)}}
var wide=matchMedia('(min-width:1001px)');addEventListener('scroll',function(){sy=wide.matches?Math.min(scrollY,900)*.75:0;req()},{passive:true});
if(fine)addEventListener('pointermove',function(e){px=(e.clientX/innerWidth-.5)*-18;py=(e.clientY/innerHeight-.5)*-12;req()},{passive:true})}
// extra reveal targets
['.lh','.filters','.strip','.built .tools'].forEach(function(s){var el=document.querySelector(s);if(el&&!el.classList.contains('rv')){el.classList.add('rv');if(s==='.lh')el.classList.add('rv-l');if(!still&&'IntersectionObserver' in window){var o=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');o.unobserve(e.target)}})},{threshold:.1});o.observe(el)}else el.classList.add('on')}});
// stat count-up (final text identical)
var sts=[].slice.call(document.querySelectorAll('.st b'));
sts.forEach(function(b){var t=b.textContent,m=t.match(/^(\d+)(.*)$/);if(!m||still)return;var n=+m[1],suf=m[2];b.textContent='0'+suf;
var o=new IntersectionObserver(function(es){if(!es[0].isIntersecting)return;o.disconnect();var t0=performance.now(),D=1100;(function step(now){var p=Math.min(1,(now-t0)/D),e=1-Math.pow(1-p,3);b.textContent=Math.round(n*e)+suf;if(p<1)requestAnimationFrame(step);else b.textContent=t})(t0)},{threshold:.4});o.observe(b)});
// lazy videos: load + play only when visible
var vids=[].slice.call(document.querySelectorAll('video[data-src]'));
function load(v){if(!v.src){v.src=v.getAttribute('data-src')}}
if(still){/* posters only */}
else if('IntersectionObserver' in window){var vio=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;if(e.isIntersecting){load(v);var p=v.play();if(p&&p.catch)p.catch(function(){})}else if(!v.paused)v.pause()})},{rootMargin:'120px'});vids.forEach(function(v){vio.observe(v)})}
else vids.forEach(function(v){load(v);v.autoplay=true});
// nsfw gate
document.querySelectorAll('.nsfw-pill').forEach(function(b){b.addEventListener('click',function(e){e.preventDefault();e.stopPropagation();b.parentNode.classList.add('revealed')})});
})();
