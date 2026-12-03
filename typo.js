// ===== v4 text animation =====
(function(){
var still=H.classList.contains('static')||RM;
// hero: staggered line reveal (eyebrow, headline, lede, buttons)
var hero=document.querySelector('.hero > div');
if(hero){[].slice.call(hero.children).forEach(function(el,k){el.classList.add('sl');el.style.setProperty('--sl',k)});
if(still)hero.classList.add('is-shown');else requestAnimationFrame(function(){requestAnimationFrame(function(){hero.classList.add('is-shown')})})}
// hero keyword selection frame + cursor, after the headline lands
var hw=document.querySelector('.hero-word');
if(hw){var b=document.createElement('span');b.className='selbox';b.setAttribute('aria-hidden','true');b.innerHTML='<i></i><i></i><i></i><i></i>';hw.appendChild(b);
if(!still){var c=document.createElementNS('http://www.w3.org/2000/svg','svg');c.setAttribute('class','cur');c.setAttribute('viewBox','0 0 16 16');c.setAttribute('aria-hidden','true');c.innerHTML='<path d="M2 1.5l11 5.2-4.6 1.3L6.6 13z" fill="#0a0a0a" stroke="#fff" stroke-width="1.1" stroke-linejoin="round"/>';hw.appendChild(c);
setTimeout(function(){hw.classList.add('sel')},850);setTimeout(function(){c.style.opacity='0'},2600)}else hw.classList.add('sel')}
// section heads, stats labels, law: stagger reveal on scroll
function arm(group,items){items.forEach(function(el,k){if(!el)return;el.classList.add('sl');el.style.setProperty('--sl',k)});
if(still||!('IntersectionObserver' in window)){group.classList.add('is-shown');return}
var o=new IntersectionObserver(function(es){if(es[0].isIntersecting){group.classList.add('is-shown');o.disconnect()}},{threshold:.2});o.observe(group)}
var lh=document.querySelector('.lh');if(lh)arm(lh,[lh.querySelector('h2'),lh.querySelector('p')]);
var bt=document.querySelector('.built');if(bt)arm(bt,[bt.querySelector('p')]);
document.querySelectorAll('.st').forEach(function(s){arm(s,[s.querySelector('b'),s.querySelector('span')])});
})();
