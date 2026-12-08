#!/usr/bin/env python3
"""Solis · Ege Güneşi Aşama 2: yazılı logo, sekme simgesi, açılış ekranı, yeni menü kabuğu, Ekip düğmesi.
Kaynak: <BASE>:index.html (Aşama 1 çıktısı) -> zs/index.html"""
import re, subprocess, sys, urllib.parse

ZS = '/home/claude/zs'; B = '/home/claude/build'
BASE = sys.argv[1] if len(sys.argv) > 1 else 'p1'
out = subprocess.check_output(['git', '-C', ZS, 'show', BASE + ':index.html']).decode('utf-8')

def rep(old, new, count=1):
    global out
    n = out.count(old)
    assert n == count, (old[:80], n)
    out = out.replace(old, new)

# ---------- yazılı logo (harf aralığı eşitlenmiş: i ve son s sola alındı) ----------
WORD_PATHS = (
    '<path d="M 30 14.5 C 27.5 11, 22.5 9.5, 17 9.5 C 10.8 9.5, 6.5 13, 6.5 17.8 C 6.5 23, 11.5 24.8, 19 26.2 C 26.5 27.6, 31.5 29.8, 31.5 35.2 C 31.5 40.5, 26.5 44, 19.2 44 C 12.8 44, 8 41.8, 5.8 38.2" stroke="{c}" stroke-width="5.6" stroke-linecap="round" stroke-linejoin="round"/>'
    '<path d="M 44 31.5 A 12 12 0 1 0 68 31.5 A 12 12 0 1 0 44 31.5" stroke="{c}" stroke-width="5.4" stroke-linecap="round"/>'
    '<path d="M 81 9 L 81 43.5" stroke="{c}" stroke-width="5.6" stroke-linecap="round"/>'
    '<path d="M 95 21.5 L 95 43.5" stroke="{c}" stroke-width="5.6" stroke-linecap="round"/>'
    '<circle cx="95" cy="11.5" r="3.8" fill="{d}"/>'
    '<g transform="translate(-11 0)"><path d="M 141 24 C 138.8 21, 134.8 19.5, 130 19.5 C 124.2 19.5, 120.5 22.4, 120.5 26.2 C 120.5 30.2, 124.8 31.5, 131 32.6 C 137.2 33.7, 141.5 35.4, 141.5 39.2 C 141.5 42.8, 137.2 44.5, 131 44.5 C 125.5 44.5, 121.5 42.8, 119.5 40" stroke="{c}" stroke-width="5.4" stroke-linecap="round" stroke-linejoin="round"/></g>')
VBW = 136  # viewBox genişliği
def word_svg(h, c='currentColor', d='#F4B63D', cls='solis-word'):
    w = round(h * VBW / 50)
    return ('<svg class="%s" width="%d" height="%d" viewBox="0 0 %d 50" fill="none" role="img" aria-label="Solis">' % (cls, w, h, VBW)
            + WORD_PATHS.replace('{c}', c).replace('{d}', d) + '</svg>')

js_word = ("const solisWord=(h=22,c='currentColor',d='#F4B63D')=>`<svg class=\"solis-word\" width=\"${Math.round(h*%d/50)}\" height=\"${h}\" viewBox=\"0 0 %d 50\" fill=\"none\" role=\"img\" aria-label=\"Solis\">" % (VBW, VBW)
           + WORD_PATHS.replace('{c}', '${c}').replace('{d}', '${d}') + "</svg>`;\n")

MARK = ('<rect width="100" height="100" rx="22.5" fill="#FCF3E3"/>'
        '<path class="dh-arc" d="M 29 53 A 21 21 0 0 0 71 53" stroke="#D65A38" stroke-width="10" stroke-linecap="round"/>'
        '<circle class="dh-sun" cx="50" cy="42" r="12.5" fill="#F4B63D"/><circle class="dh-dot" cx="65.5" cy="33.5" r="4.8" fill="#4B7048"/>')

# ---------- head: sekme simgesi ----------
fav = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" fill="none">' + re.sub(r' class="[^"]*"', '', MARK) + '</svg>'
rep('<title>Solis — Otel &amp; Dil Akademisi</title>',
    '<title>Solis — Otel &amp; Dil Akademisi</title><link rel="icon" type="image/svg+xml" href="data:image/svg+xml,' + urllib.parse.quote(fav, safe="/:=,'()") + '">')

# ---------- CSS ----------
rep('</style></head>', open(B + '/layer2.css').read() + '</style></head>')

# ---------- açılış ekranı ----------
splash = ('<div id="splash" aria-hidden="true"><svg width="112" height="112" viewBox="0 0 100 100" fill="none">' + MARK + '</svg>'
          '<div class="splash-wordmark">' + word_svg(38) + '</div><div class="splash-greeting" id="splashGreeting"></div></div>'
          '<script>' + open(B + '/splash.js').read() + '</script>')
rep('<body><div id="app"></div>', '<body>' + splash + '<div id="app"></div>')
rep("  render()})();\n\n</script></body></html>", "  render()})();\ntry{window.solisSplash&&solisSplash.ready()}catch(e){}\n</script></body></html>")

# ---------- yardımcılar ----------
helpers = js_word + r"""IC.moon='<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>';
const TEAM_KEYS=['sor','panel','kutu'];
const teamTabs=()=>T.uid?[['sor','msg','Hocaya Sor'],isStaff()?['panel','panel','Panel']:['kutu','inbox','Kutu']]:[];
const teamCount=k=>{try{return k=='sor'?qaCount():k=='panel'?(T.uid&&isStaff()?panelCount():0):k=='kutu'?(T.uid&&!isStaff()?kutuCount():0):0}catch(e){return 0}};
function atRoot(){return !(V.as||V.pr||V.rep||V.kv||V.st||V.pzs||V.rqf||V.mv||V.mt||V.room!=null||V.pal||V.dk||V.gm||V.ex||V.sess||V.g||V.ls||V.ot!=null||(V.pn&&V.pn.sel))}
function teamBtn(inHead){if(!T.uid)return '';const on=TEAM_KEYS.includes(V.tab);
  return `<div class="teamwrap${inHead?' inhead':''}"><button class="teambtn${on||V.tm?' on':''}" onclick="V.tm=!V.tm;render()" aria-haspopup="true" aria-expanded="${V.tm?'true':'false'}">${ico('user')}<span>Ekip</span><em class="bdg" id="bdg-ekip" style="display:none"></em></button>${V.tm?`<div class="teamscrim" onclick="V.tm=null;render()"></div><div class="teampop" role="menu">${teamTabs().map(t=>{const n=teamCount(t[0]);return `<button class="${V.tab==t[0]?'on':''}" role="menuitem" onclick="go('${t[0]}')"><i>${ico(t[1])}</i><span>${t[2]}</span>${n?`<em class="bdg">${n>9?'9+':n}</em>`:''}</button>`}).join('')}</div>`:''}</div>`}
function navHtml(){const bd=k=>['yaris','bulmaca','sinav','kutu','panel','sor'].includes(k)?`<em class="bdg" id="bdg-${k}" style="display:none"></em>`:'';
  const btn=t=>`<button class="${V.tab==t[0]?'on':''}" onclick="go('${t[0]}')"${V.tab==t[0]?' aria-current="page"':''}><i>${ico(t[1])}</i><span>${t[2]}</span>${bd(t[0])}</button>`;
  const main=curTabs().filter(t=>!TEAM_KEYS.includes(t[0])),team=teamTabs(),th=solisTheme.get();
  return `<nav aria-label="Ana menü"><div class="nav-brand">${solisLogo(36)}${solisWord(24)}</div><div class="nav-tabs">${main.map(btn).join('')}</div>${team.length?`<div class="nav-team"><b>Ekip</b>${team.map(btn).join('')}</div>`:''}<div class="nav-foot"><button class="nav-theme" onclick="themeNext()" aria-label="Görünümü değiştir"><i>${ico(th=='dark'?'moon':'sun')}</i><span>${th=='system'?'Sistem teması':th=='dark'?'Koyu tema':'Açık tema'}</span></button></div></nav>`}
function themeNext(){const o=['system','light','dark'];solisTheme.set(o[(o.indexOf(solisTheme.get())+1)%3]);render()}
"""
i = out.index("const ico=(n,c='')=>")
j = out.index('\n', i) + 1
out = out[:j] + helpers + out[j:]

# ---------- render(): yeni kabuk ----------
old_nav = re.search(r"app\.innerHTML=`<main>\$\{v\}</main>`\+\(nav\?`<nav>.*?</nav>`:''\);enFix\(app\);", out, re.S)
assert old_nav, 'render nav'
new_nav = ("const tb=nav&&!!T.uid&&atRoot()&&V.tab!='today';if(tb)app.className+=' hasteam';"
           "app.innerHTML=`<main>${tb?teamBtn(false):''}${v}</main>`+(nav?navHtml():'');"
           "document.body.classList.toggle('hasnav',!!nav);document.body.classList.toggle('focus',!!(nav&&V.ls));enFix(app);")
out = out[:old_nav.start()] + new_nav + out[old_nav.end():]
rep("function go(t){if(typeof stStop=='function')stStop();", "function go(t){V.tm=null;if(typeof stStop=='function')stStop();")
rep("set('bdg-panel',T.uid&&isStaff()?panelCount():0);", "set('bdg-panel',T.uid&&isStaff()?panelCount():0);set('bdg-ekip',teamCount('sor')+teamCount('panel')+teamCount('kutu'));")

# ---------- üst marka çubuğu ve giriş ekranı ----------
rep('<div class="sbrand-txt"><b>SOLIS</b><span>Otel &amp; Dil Akademisi</span></div>', '<div class="sbrand-txt"><b>${solisWord(19)}</b><span>Otel &amp; Dil Akademisi</span></div>')
rep('<div class="sact">${m?', '<div class="sact">${teamBtn(true)}${m?')
rep('<h1>SOLIS</h1>', '<h1>${solisWord(40)}</h1>', 2)


# ---------- tema: Android köprüsü (sistem gece modu + çubuk renkleri) ----------
rep("function apply(){var p=get(),dark=p=='dark'||(p=='system'&&!!(m&&m.matches));",
    "function sysDark(){try{var a=window.AndroidTTS;if(a&&a.night)return a.night()=='1'}catch(e){}return !!(m&&m.matches)}\nfunction apply(){var p=get(),dark=p=='dark'||(p=='system'&&sysDark());")
rep("if(t)t.setAttribute('content',dark?'#161311':'#FAF6F0')}", "if(t)t.setAttribute('content',dark?'#161311':'#FAF6F0');try{var a=window.AndroidTTS;if(a&&a.bars)a.bars(dark?'dark':'light')}catch(e){}}")

open(ZS + '/index.html', 'w', encoding='utf-8').write(out)
print('ok bytes', len(out))
