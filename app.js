(function(){
var still=matchMedia('(prefers-reduced-motion: reduce)').matches;
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};
var menu=$('.menu');if(menu)menu.onclick=function(){var o=$('nav').classList.toggle('open');menu.setAttribute('aria-expanded',o)};
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});$$('.rv').forEach(function(x){io.observe(x)})}else{$$('.rv').forEach(function(x){x.classList.add('in')})}

/* parcels ride the belt, get scanned and drop into their SKU bin */
var so=$('.sorter');
if(so&&!still){var bins=$$('.bin',so),skus=['Cycle light','Cycle lock','Induction grill'],live=0;
 var drop=function(){if(document.hidden||live>3)return;live++;var k=Math.floor(Math.random()*3),el=document.createElement('div');el.className='lbl';el.innerHTML=skus[k]+'<i></i>Order';so.appendChild(el);
  var w=so.clientWidth,b=bins[k],x=b.offsetLeft+b.offsetWidth/2-el.offsetWidth/2,mid=w*.46-48;
  var a=el.animate([{transform:'translate(-60px,0)',opacity:0},{transform:'translate(0,0)',opacity:1,offset:.08},{transform:'translate('+mid+'px,0)',offset:.45},{transform:'translate('+x+'px,0)',offset:.68},{transform:'translate('+x+'px,230px) rotate('+(k-1)*9+'deg) scale(.6)',opacity:0}],{duration:4200,easing:'linear'});
  a.onfinish=function(){el.remove();live--;var n=$('b',b);n.textContent=+n.textContent+1;b.classList.add('hit');setTimeout(function(){b.classList.remove('hit')},260)}};
 drop();setInterval(drop,1300)}

/* try the stock rule */
var sb=$('.stockbox');
if(sb){var num=$('.num',sb),log=$('.log',sb),n=25,open=0;
 var say=function(t){var li=document.createElement('li');li.textContent=t;log.prepend(li);while(log.children.length>3)log.lastChild.remove();num.textContent=n;num.classList.remove('bump');void num.offsetWidth;num.classList.add('bump')};
 sb.addEventListener('click',function(e){var a=e.target.getAttribute('data-a');if(!a)return;
  if(a==='order'){if(!n)return say('No stock left to block.');n--;open++;say('New order: 1 piece blocked.')}
  else if(a==='cancel'){if(!open)return say('Place an order first.');n++;open--;say('Cancelled before the label: stock is back.')}
  else{if(!open)return say('Place an order first.');open--;say('Label taken, then cancelled: it returns through Putaway.')}})}

/* parcel journey and timeline follow the scroll */
var j=$('.journey'),line=$('.line');
function onScroll(){var h=innerHeight;
 if(j){var r=j.getBoundingClientRect(),p=Math.max(0,Math.min(1,(h*.85-r.top)/(h*.6)));j.style.setProperty('--p',p*100+'%');$$('.stop',j).forEach(function(s,i){s.classList.toggle('on',p>=i/5)})}
 if(line){var l=line.getBoundingClientRect(),d=Math.max(0,Math.min(l.height,h*.6-l.top));line.style.setProperty('--h',d+'px');$$('article',line).forEach(function(a){a.classList.toggle('on',a.offsetTop<d)})}}
if(j||line){addEventListener('scroll',onScroll,{passive:true});addEventListener('resize',onScroll);onScroll()}

/* labels sorting themselves by SKU */
var sd=$('.sortdemo');
if(sd){var items=$$('div',sd),sorted=false;
 var place=function(){var order=items.slice();if(sorted)order.sort(function(a,b){return a.dataset.k.localeCompare(b.dataset.k)});order.forEach(function(el,i){el.style.top=i*66+'px'})};
 place();if(!still)setInterval(function(){sorted=!sorted;place()},2600);else{sorted=true;place()}}

/* enquiry */
var f=$('#enquiry');
if(f){var msg=$('.msg',f),btn=$('button',f);
 fetch(f.action).catch(function(){}); // wakes the server while the form is being filled
 f.addEventListener('submit',function(e){e.preventDefault();msg.className='msg';
  if(!f.reportValidity())return;
  var d={};new FormData(f).forEach(function(v,k){d[k]=v});
  btn.disabled=true;btn.textContent='Sending…';msg.className='msg';msg.textContent='Sending, please wait a few seconds.';
  fetch(f.action,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(d)})
  .then(function(r){return r.json()}).then(function(r){if(!r.ok)throw new Error(r.error);f.reset();msg.className='msg good';msg.textContent='Enquiry sent. We will call or email you.'})
  .catch(function(x){msg.className='msg bad';msg.textContent=(x&&x.message&&!/fetch|JSON/i.test(x.message)?x.message:'Could not send.')+' You can also write to support@sellorganise.online.'})
  .then(function(){btn.disabled=false;btn.textContent='Send enquiry'})})}
})();
