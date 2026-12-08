import asyncio,sys,os
from playwright.async_api import async_playwright
from PIL import Image
URL='file:///home/claude/zs/index.html'
theme=sys.argv[1];out=sys.argv[2];W=int(sys.argv[3]) if len(sys.argv)>3 else 390;H=int(os.environ.get('H','1180'))
only=sys.argv[4].split(',') if len(sys.argv)>4 else None
def team(role): return """logout=function(){};tCheckMe=function(){};T.cfg=T.cfg||{url:'https://x.invalid',k:'k',t:'zs-x'};T.loaded=true;T.live=true;T.uid='u1';const _wk=wkOf(today());
T.D=Object.assign(T.D||{},{users:{u1:{n:'Ufuk Gülen',u:'ufuk',r:'%s',a:true},u2:{n:'Altay Demir',u:'altay',r:'student',a:true},u3:{n:'İrem Kaya',u:'irem',r:'teacher',a:true},u4:{n:'Beyza Aksoy',u:'beyza',r:'student',a:true}},
progress:{u2:{xp:900,lv:'Zil Çalan Komi',ls:{a:1,b:1},t:Date.now()-36e5},u4:{xp:300,lv:'Anahtar Avcısı',ls:{a:1},t:Date.now()-864e5}},
lb:{u2:{wk:_wk,wx:520,xp:900,lv:'Stajyer',sk:2},u4:{wk:_wk,wx:210,xp:400,lv:'Çırak'}},
msgs:{u2:{m1:{f:'u2',x:'Hocam check-in sınavında 7. soruyu anlamadım, bakabilir misiniz?',at:Date.now()-72e5},m2:{f:'u1',x:'Tabii. "Could you" ile başlayan kalıbı tekrar et, yarın birlikte bakalım.',at:Date.now()-36e5}},u1:{m1:{f:'u1',x:'Hocam ödevi yarın teslim etsem olur mu?',at:Date.now()-72e5},m2:{f:'u3',x:'Olur, cuma gününe kadar vaktin var.',at:Date.now()-36e5}}},
qa:{q1:{f:'u2',x:"Misafir 'Can I get a late check-out?' dedi, ne cevap vermeliyim?",at:Date.now()-9e6,st:'ans',r:{r1:{f:'u3',x:'"Certainly, let me check availability for you." diyebilirsin.',at:Date.now()-8e6}}},q2:{f:'u1',x:"'Complimentary' ile 'free' arasındaki fark ne?",at:Date.now()-3e6,st:'open'}},
homework:{h1:{t:'Check-in cümlelerini çalış',x:'Otel sekmesindeki Giriş bölümünü dinle ve sesli tekrar et.',by:'u3',at:Date.now()-2e8,to:'all',due:'2026-12-12'},h2:{t:'Sayılar ve tarihler',by:'u3',at:Date.now()-4e8,to:'all'}},hwdone:{h2:{u1:{at:Date.now()-3e8},u2:{at:Date.now()-3e8}}},hwgrade:{h2:{u1:{g:90,n:'Çok iyi'}}}});""" % role
SOLO="T.uid=null;T.cfg=null;"
STEPS=[
 ('giris',"saveJ('zs_solo',null);V={tab:'today'};render()",None),
 ('giris2',"T.cfg={url:'https://x.invalid',k:'k',t:'zs-x'};V={tab:'today'};render()",None),
 ('kurulum',"T.cfg=null;V={tab:'today',gate:'setup'};render()",None),
 ('ayar',"saveJ('zs_solo',1);V={tab:'today'};go('road')",None),
 ('ayar2',"saveJ('zs_solo',1);go('road');window.__sc=2100",None),
 ('sinavlar',"go('sinav')",None),
 ('ders_otel',"go('gram');V.dseg=1;render()",None),('hafiza',"go('gram');V.dseg=2;render()",None),('ozet',"go('gram');V.dseg=3;render()",None),
 ('hikayeler',"go('gram');V.dseg=4;render()",None),
 ('hikaye',"go('gram');stOpen(STORIES[0].id)",None),
 ('rapor',"V.st=null;openReport()",None),('hata',"V.rep=null;go('gram');try{mistAdd&&0}catch(e){};V.dseg=0;render()",None),
 ('panel',"go('panel')",'owner'),
 ('p_defter',"go('panel');V.pn={t:'defter'};render()",'owner'),
 ('p_odev',"go('panel');V.pn={t:'odev'};render()",'owner'),
 ('p_analiz',"go('panel');V.pn={t:'analiz'};render()",'owner'),
 ('p_ilan',"go('panel');V.pn={t:'ilan'};render()",'owner'),
 ('p_cmp',"go('panel');V.pn={t:'cmp'};render()",'owner'),
 ('p_takim',"go('panel');V.pn={t:'takim'};render()",'owner'),
 ('p_sinav',"go('panel');V.pn={t:'sinav'};render()",'owner'),
 ('p_kul',"go('panel');V.pn={t:'kul'};render()",'owner'),
 ('ogrenci',"go('panel');V.pn={t:'ogr',sel:'u2',st:'ozet'};render()",'owner'),
 ('o_msg',"go('panel');V.pn={t:'ogr',sel:'u2',st:'msg'};render()",'owner'),
 ('o_karne',"go('panel');V.pn={t:'ogr',sel:'u2',st:'karne'};render()",'owner'),
 ('sor_hoca',"V.pn=null;V.qf=null;go('sor')",'owner'),
 ('karne',"V.rep=null;V.pr=null;(()=>{const K=makeKarne('u1',{by:'u3',note:'Gayet iyi gidiyorsun.'});K.pub=1;T.D.karne={u1:{k1:K}};openKarne('u1','k1')})()",'student'),
 ('yazdir',"V.kv=null;V.pr={k:'hw',id:'h1',uid:'u1'};render()",'student'),
 ('kutu',"V.pr=null;V.kv=null;go('kutu')",'student'),
 ('sor',"V.qf=null;go('sor')",'student'),
 ('hesap',"go('road');window.__sc=700",'student'),
]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1,color_scheme='dark' if theme=='dark' else 'light');pg=await ctx.new_page()
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:160]))
        await pg.goto(URL);await pg.wait_for_timeout(1200)
        await pg.evaluate("(document.getElementById('splash')||{remove(){}}).remove()");await pg.get_by_text('Tek başıma kullanacağım').click();await pg.wait_for_timeout(400)
        await pg.evaluate("const st=document.createElement('style');st.textContent='.conf,#toast,.fx-cele,.fx-xp{display:none!important}main,main>*{animation:none!important}';document.head.appendChild(st);window.SEGSIDX=0;window.LABIDX=0;")
        ims=[]
        for n,js,role in STEPS:
            if only and n not in only: continue
            try:
                await pg.evaluate("window.__sc=0;"+(team(role) if role else SOLO)+js)
            except Exception as e: errs.append(n+': '+str(e)[:200])
            await pg.wait_for_timeout(300);await pg.evaluate("window.scrollTo(0,window.__sc||0)");await pg.wait_for_timeout(120)
            await pg.screenshot(path=f'/tmp/_7_{n}.png');ims.append((n,Image.open(f'/tmp/_7_{n}.png').convert('RGB')))
        cols=min(len(ims),5 if W<600 else 2);rows=(len(ims)+cols-1)//cols;P=10
        sh=Image.new('RGB',(cols*(W+P)+P,rows*(H+P)+P),(128,128,138))
        for i,(n,im) in enumerate(ims): sh.paste(im,(P+(i%cols)*(W+P),P+(i//cols)*(H+P)))
        sh.save(out);print(out,sh.size,'ERRS',errs)
        await b.close()
asyncio.run(main())
