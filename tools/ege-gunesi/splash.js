(function(){var el=document.getElementById('splash');if(!el)return;var t0=Date.now(),ready=false,gone=false,red=false;
try{red=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches}catch(e){}
try{var h=new Date().getHours(),g=h>=5&&h<11?['Günaydın, bugün 5 dakikan var mı?','Güneş yükseldi, bugünkü adımın hazır.']:h>=11&&h<18?['Hoş geldin, 3 yeni cümleyle güne başla.','Vardiya öncesi kısa bir ısınmaya ne dersin?']:['İyi akşamlar, 2 dakikalık tekrar bile yeter.'];
document.getElementById('splashGreeting').textContent=g[Math.floor(Math.random()*g.length)]}catch(e){}
function hide(){if(gone)return;gone=true;el.className='is-done';setTimeout(function(){if(el.parentNode)el.parentNode.removeChild(el)},red?220:520)}
function tick(){if(gone)return;var need=red?700:1650,left=need-(Date.now()-t0);if(ready&&left<=0)hide();else setTimeout(tick,Math.max(60,Math.min(left,200)))}
window.solisSplash={ready:function(){ready=true;tick()},hide:hide};
setTimeout(hide,6000)})();
