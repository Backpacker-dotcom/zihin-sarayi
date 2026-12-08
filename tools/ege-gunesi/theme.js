(function(){var k='solis-theme',d=document.documentElement,m=window.matchMedia?matchMedia('(prefers-color-scheme: dark)'):null;
function get(){try{var v=localStorage.getItem(k);return v=='light'||v=='dark'?v:'system'}catch(e){return 'system'}}
function apply(){var p=get(),dark=p=='dark'||(p=='system'&&!!(m&&m.matches));if(dark)d.setAttribute('data-theme','dark');else d.removeAttribute('data-theme');var t=document.querySelector('meta[name=theme-color]');if(t)t.setAttribute('content',dark?'#161311':'#FAF6F0')}
window.solisTheme={get:get,set:function(v){try{if(v=='system')localStorage.removeItem(k);else localStorage.setItem(k,v)}catch(e){}apply()},apply:apply};
apply();if(m){try{m.addEventListener('change',apply)}catch(e){try{m.addListener(apply)}catch(x){}}}})();
