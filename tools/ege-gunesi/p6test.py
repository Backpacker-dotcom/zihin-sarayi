import asyncio,sys
from playwright.async_api import async_playwright
from PIL import Image
URL='file:///home/claude/zs/index.html'
theme=sys.argv[1] if len(sys.argv)>1 else 'light';out=sys.argv[2] if len(sys.argv)>2 else '/home/claude/work/p6.png';RED=len(sys.argv)>3 and sys.argv[3]=='reduce'
W,H=390,844
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1,color_scheme=theme,reduced_motion='reduce' if RED else 'no-preference');pg=await ctx.new_page()
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto(URL);await pg.wait_for_timeout(1200)
        await pg.evaluate("(document.getElementById('splash')||{remove(){}}).remove()");await pg.get_by_text('Tek başıma kullanacağım').click();await pg.wait_for_timeout(500)
        ims=[];R={}
        async def shot(n,delay=0):
            if delay: await pg.wait_for_timeout(delay)
            await pg.screenshot(path=f'/tmp/_6_{n}.png');ims.append(Image.open(f'/tmp/_6_{n}.png').convert('RGB'))
        ev=pg.evaluate
        # 1 nav flag
        await ev("go('gram')");R['nav_on']=await ev("document.body.classList.contains('fx-nav')")
        await ev("render()");R['nav_off']=not await ev("document.body.classList.contains('fx-nav')")
        # 2 lesson quiz: correct mc
        await ev("openL(0);lStart()");await pg.wait_for_timeout(100)
        await ev("(()=>{const l=V.ls;let g=0;while(l.qs[l.qi].k!='mc'&&g++<30){l.qi++;lSetup()}render()})()")
        q=await ev("(()=>{const q=V.ls.qs[V.ls.qi];return {k:q.k,a:q.a}})()");R['q']=q
        if q['k']=='mc':
            await pg.locator('.opt').nth(q['a']).click()
        await pg.wait_for_timeout(140)
        R['pop']=await ev("document.querySelectorAll('.fx-pop').length");R['check']=await ev("document.querySelectorAll('.fx-check').length");R['sparks']=await ev("document.querySelectorAll('.fx-sparks i').length")
        await shot('dogru',120);R['xpchip']=await ev("(document.querySelector('.fx-xp')||{}).textContent||null")
        # wrong
        await ev("(()=>{const l=V.ls;let i=l.qs.findIndex((q,j)=>j>l.qi&&q.k=='mc');l.qi=i;l.rev=false;lSetup();render()})()")
        q=await ev("(()=>{const q=V.ls.qs[V.ls.qi];return {k:q.k,a:q.a,n:q.o.length}})()")
        await pg.locator('.opt').nth((q['a']+1)%q['n']).click();await pg.wait_for_timeout(120)
        R['sway']=await ev("document.querySelectorAll('.fx-sway').length");await shot('yanlis',100)
        # lesson finish
        await ev("V.ls.score=V.ls.n0;lFinish()");await shot('dersbitti',700)
        R['hop']=await ev("document.querySelectorAll('.pamuk-hop').length");R['conf']=await ev("document.querySelectorAll('.conf i').length")
        await pg.wait_for_timeout(3600)
        # celebrations
        await ev("V.ls=null;go('today');FX.q.length=0")
        await pg.wait_for_timeout(4500)
        await ev("document.querySelectorAll('.fx-cele').forEach(e=>e.remove());FX.q.length=0;FX.busy=false;fxCelebrate({k:'badge',e:BADGES[0][1],t:BADGES[0][2]})");await shot('rozet',1300)
        await ev("document.querySelectorAll('.fx-cele').forEach(e=>e.remove());FX.q.length=0;FX.busy=false;fxCelebrate({k:'level',t:LEVELS[3][1]})");await shot('unvan',1000)
        await ev("document.querySelectorAll('.fx-cele').forEach(e=>e.remove());FX.q.length=0;FX.busy=false;fxCelebrate({k:'streak',n:7})");await shot('seri',900)
        await ev("document.querySelectorAll('.fx-cele').forEach(e=>e.remove());FX.q.length=0;FX.busy=false")
        # real level-up via addXP
        await ev("S.xp=LEVELS[1][0]-5;S.lvB=0;S.feedInit=1;addXP(20)");await pg.wait_for_timeout(1300)
        R['levelReal']=await ev("[...document.querySelectorAll('.fx-cele')].map(e=>e.className+': '+e.textContent).join(' | ')")
        await pg.wait_for_timeout(9000);await ev("document.querySelectorAll('.fx-cele').forEach(e=>e.remove());FX.q.length=0;FX.busy=false")
        # real streak
        await ev("S.log={};S.log[today()-1]=1;S.log[today()-2]=1;FX.sk=null;fxStreakCheck();S.log[today()]=1;save()");await pg.wait_for_timeout(1300)
        R['streakReal']=await ev("[...document.querySelectorAll('.fx-cele')].map(e=>e.className+': '+e.textContent).join(' | ')")
        R['queueDrain']=None
        await pg.wait_for_timeout(8000);R['queueDrain']=await ev("document.querySelectorAll('.fx-cele').length+'/'+FX.q.length+'/'+FX.busy")
        # game
        await ev("go('yaris');gmStart('sv')");a=await ev("V.gm.qs[V.gm.i].a");await pg.locator('.opt').nth(a).click();await pg.wait_for_timeout(150)
        R['gamePop']=await ev("document.querySelectorAll('.fx-pop').length");await shot('oyun',100)
        cols=len(ims);P=10;sh=Image.new('RGB',(cols*(W+P)+P,H+2*P),(128,128,138))
        for i,im in enumerate(ims): sh.paste(im,(P+i*(W+P),P))
        sh.save(out);print(out,sh.size);print(R);print('ERRS',errs)
        await b.close()
asyncio.run(main())
