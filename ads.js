/* Ad slots. Leave provider and zone IDs empty until a network approves the site.
   Then set provider and paste zone IDs only. Slots stay collapsed while empty.
   Open with ?adspreview=1 to outline placeholders for a local preview. */
var ADS={
  provider:'hilltopads',
  preview:false,
  nativeEvery:9,
  verifyMetaName:'',
  verifyMetaContent:'',
  zones:{top:'HT_TOP',native:'',sticky:'HT_STICKY'}
};
var STICKY_KEY='nsfwai_ad_sticky_closed_v1';
function adsPreviewOn(){
  if(ADS.preview)return true;
  try{return /(?:^|[?&])adspreview=1(?:&|$)/.test(location.search)}catch(e){return false}
}
function adsHasZone(z){return !!(z&&String(z).replace(/^\s+|\s+$/g,''))}
function adsShouldShow(kind){
  if(adsPreviewOn())return true;
  return !!(ADS.provider&&adsHasZone(ADS.zones[kind]));
}
function adsFill(el,zone,label){
  if(!el)return;
  var inner=el.querySelector('.ad-slot-in')||el;
  if(el.querySelector('.ad-slot-in'))inner=el.querySelector('.ad-slot-in');
  if(adsPreviewOn()){
    el.hidden=false;
    el.classList.add('is-on','ads-preview');
    if(inner)inner.innerHTML='<span class="ads-label">'+label+'</span>';
    return;
  }
  el.classList.remove('ads-preview');
  if(!ADS.provider||!adsHasZone(zone)){
    el.hidden=true;
    el.classList.remove('is-on');
    if(inner)inner.innerHTML='';
    return;
  }
  el.hidden=false;
  el.classList.add('is-on');
  el.setAttribute('data-ad-provider',ADS.provider);
  el.setAttribute('data-ad-zone',String(zone).replace(/^\s+|\s+$/g,''));
  /* Official network tags are injected here once zone IDs are pasted.
     Do not add third-party ad scripts until the account is approved. */
  if(String(zone)==='HT_TOP'){if(inner&&!inner.getAttribute('data-loaded')){inner.setAttribute('data-loaded','1');inner.innerHTML='';var anchor=document.createElement('script');inner.appendChild(anchor);var sc=document.createElement('script');sc.settings={};sc.src='//unrealistic-push.com/b.XDVNskd/GXlO0sYkWDcR/aeqmL9cu-Z_UfljkmPTT/cQ2aOTDsM/5qMDj/EqtCNKznYj4iMEzbk/ybNcQf';sc.async=true;sc.referrerPolicy='no-referrer-when-downgrade';inner.insertBefore(sc,anchor);}return}
  if(String(zone)==='HT_STICKY'){if(inner&&!inner.getAttribute('data-loaded')){inner.setAttribute('data-loaded','1');inner.innerHTML='';var a2=document.createElement('script');inner.appendChild(a2);var s2=document.createElement('script');s2.settings={};s2.src='//unrealistic-push.com/bFX_V.sldmG/lH0uYnW-cS/YeUm/9yuWZAUAlXkHPQTocA2-OGDDMY5vMHz/c/tfNazeYA4qM/zmkH0aMgQO';s2.async=true;s2.referrerPolicy='no-referrer-when-downgrade';inner.insertBefore(s2,a2);}return}
  if(String(zone).charAt(0)==='<'){if(inner)inner.innerHTML=zone;return}
  if(inner)inner.innerHTML='';
}
function adsReflow(){
  var grid=document.querySelector('.grid');
  if(!grid)return;
  [].slice.call(grid.querySelectorAll('.ad-native')).forEach(function(n){n.parentNode.removeChild(n)});
  if(!adsShouldShow('native'))return;
  var cards=[].slice.call(grid.querySelectorAll('.card')).filter(function(c){return c.className.indexOf('hide')===-1});
  var every=ADS.nativeEvery||9;
  for(var i=every-1;i<cards.length;i+=every){
    var slot=document.createElement('aside');
    slot.className='ad-slot ad-native';
    slot.setAttribute('data-ad','native');
    slot.setAttribute('aria-label','Advertisement');
    var box=document.createElement('div');
    box.className='ad-slot-in';
    slot.appendChild(box);
    adsFill(slot,ADS.zones.native,'ad slot: in-feed native');
    if(cards[i].nextSibling)grid.insertBefore(slot,cards[i].nextSibling);
    else grid.appendChild(slot);
  }
}
function adsInit(){
  if(ADS.verifyMetaName&&ADS.verifyMetaContent){
    var head=document.head,exists=head.querySelector('meta[name="'+ADS.verifyMetaName+'"]');
    if(!exists){
      var m=document.createElement('meta');
      m.setAttribute('name',ADS.verifyMetaName);
      m.setAttribute('content',ADS.verifyMetaContent);
      head.appendChild(m);
    }
  }
  if(ADS.provider&&!window.__htInpage){window.__htInpage=1;var a3=document.createElement('script');document.body.appendChild(a3);var s3=document.createElement('script');s3.settings={};s3.src='//unrealistic-push.com/bMX.VMssdVGJls0rYUWRcA/ueimy9luFZVUwl/k-PkTmcn2/O/DfMa5/NmTqMatIN/zYY/4BMhzskB1qNhwB';s3.async=true;s3.referrerPolicy='no-referrer-when-downgrade';document.body.insertBefore(s3,a3);}
  var top=document.getElementById('ad-top');
  if(top)adsFill(top,ADS.zones.top,'ad slot: top banner');
  adsReflow();
  var sticky=document.getElementById('ad-sticky');
  var closed=false;
  try{closed=localStorage.getItem(STICKY_KEY)==='1'}catch(e){}
  if(sticky){
    if(closed||!adsShouldShow('sticky')){
      sticky.hidden=true;
      sticky.classList.remove('is-on','ads-preview');
    }else{
      adsFill(sticky,ADS.zones.sticky,'ad slot: sticky 320x50');
    }
    var btn=document.getElementById('ad-sticky-x');
    if(btn)btn.addEventListener('click',function(){
      sticky.hidden=true;
      sticky.classList.remove('is-on');
      document.documentElement.classList.remove('ad-sticky-open');
      try{localStorage.setItem(STICKY_KEY,'1')}catch(e){}
    });
    if(!sticky.hidden)document.documentElement.classList.add('ad-sticky-open');
  }
}
