import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image
URL='file:///home/claude/zs/index.html'
theme=sys.argv[1];out=sys.argv[2];W=int(sys.argv[3]) if len(sys.argv)>3 else 390;H=844 if W<600 else 800
only=sys.argv[4].split(',') if len(sys.argv)>4 else None
TEAMJS="""T.uid='u1';const wk=wkOf(today());T.D=Object.assign(T.D||{},{users:{u1:{n:'Ufuk Gülen',r:'student',a:true},u2:{n:'Altay Demir',r:'student',a:true},u3:{n:'İrem Kaya',r:'student',a:true},u4:{n:'Beyza Aksoy',r:'student',a:true},u5:{n:'Mert Yıldız',r:'student',a:true}},lb:{u1:{wk,wx:410,xp:1200,lv:'Stajyer',sk:4},u2:{wk,wx:520,xp:900,lv:'Stajyer',sk:2},u3:{wk,wx:380,xp:700,lv:'Çırak'},u4:{wk,wx:210,xp:400,lv:'Çırak'},u5:{wk,wx:90,xp:120,lv:'Çırak'}}});"""
STEPS=[
 ('otel',"go('otel')",0),('kelime',"go('palace')",0),('kart',"startCards(dailyQ(),'Bugünün kartları')",0),('yaris',"endSess();go('yaris')",0),
 ('otel1',"go('otel');V.ot=0;V.otab=0;render()",0),
 ('otelpro',"V.otab=2;render()",0),
 ('otelara',"V.ot=null;V.hq='towel';render()",0),
 ('desteler',"V.hq='';go('palace')",760),
 ('deste',"V.dk=decks()[0].id;render()",0),
 ('tekrar',"V.dk=null;decks()[0].ids.slice(0,6).forEach(i=>{const w=WORDS[i];S.c[w.w]={d:today(),i:1,e:2.3,n:1,m:''}});startCards(decks()[0].ids.slice(0,6),'A1 · Deste 1');cFlip()",0),
 ('bitti',"V.sess.pos=V.sess.q.length;V.sess.ok=4;render()",0),
 ('esle',"V.sess=null;go('palace');startMatch(decks()[0].ids.slice(0,6))",0),
 ('lig',"V.mt=null;"+TEAMJS+"go('yaris');render()",-1),
 ('rozet',"1",-2),
 ('rozetler',"S.bdg=S.bdg||{};BADGES.slice(0,5).forEach(b=>S.bdg[b[0]]=Date.now());const lg=BADGES.find(b=>b[5]);S.bdg[lg[0]]=Date.now();render()",-3),
 ('uccan',"gmStart('sv')",0),
 ('uccan2',"gmPick((V.gm.qs[V.gm.i].a+1)%V.gm.qs[V.gm.i].o.length)",0),
 ('bulmaca',"V.gm=null;T.uid=null;go('bulmaca')",0),
 ('ws',"(()=>{const P=PUZZLES.find(p=>p.k=='ws');S.pzu=S.pzu||{};S.pzL=S.pzL||{};S.pzL[P.id]=1;const st=pzState(P.id);if(!st.open){console.log('locked')};pzOpen(P.id,1)})()",0),
]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1,color_scheme='dark' if theme=='dark' else 'light');pg=await ctx.new_page()
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto(URL);await pg.wait_for_timeout(1200)
        await pg.evaluate("(document.getElementById('splash')||{remove(){}}).remove()");await pg.get_by_text('Tek başıma kullanacağım').click();await pg.wait_for_timeout(400)
        await pg.evaluate("const st=document.createElement('style');st.textContent='.conf,#toast{display:none!important}main{animation:none!important}';document.head.appendChild(st);")
        ims=[]
        for n,js,sc in STEPS:
            try: await pg.evaluate(js)
            except Exception as e: errs.append(n+': '+str(e)[:160])
            if only and n not in only: continue
            await pg.wait_for_timeout(350)
            if sc==-1: await pg.evaluate("(()=>{const h=[...document.querySelectorAll('h2')].find(x=>/Lig/.test(x.textContent));if(h)window.scrollTo(0,h.getBoundingClientRect().top+scrollY-12)})()")
            elif sc==-2: await pg.evaluate("(()=>{const h=[...document.querySelectorAll('h2')].find(x=>/Unvan/.test(x.textContent));if(h)window.scrollTo(0,h.getBoundingClientRect().top+scrollY-12)})()")
            elif sc==-3: await pg.evaluate("(()=>{const h=[...document.querySelectorAll('h2')].find(x=>/Rozetlerim/.test(x.textContent));if(h)window.scrollTo(0,h.getBoundingClientRect().top+scrollY-12)})()")
            else: await pg.evaluate("window.scrollTo(0,%d)"%sc)
            await pg.wait_for_timeout(250)
            await pg.screenshot(path=f'/tmp/_p_{n}.png');ims.append((n,Image.open(f'/tmp/_p_{n}.png').convert('RGB')))
        cols=min(len(ims),5 if W<600 else 2);rows=(len(ims)+cols-1)//cols;P=10
        sh=Image.new('RGB',(cols*(W+P)+P,rows*(H+P)+P),(128,128,138))
        for i,(n,im) in enumerate(ims): sh.paste(im,(P+(i%cols)*(W+P),P+(i//cols)*(H+P)))
        sh.save(out);print(out,sh.size,'ERRS',errs)
        await b.close()
asyncio.run(main())
