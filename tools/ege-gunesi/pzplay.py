import asyncio,sys
from playwright.async_api import async_playwright
URL='file://'+sys.argv[1];shot=sys.argv[2] if len(sys.argv)>2 else None
BAD=['SEX','ASS','FUCK','SHIT','DICK','TIT','SIK','AMK','GOT','BOK','PIC','ANAL','CUM','FAG','NAZI','KKK','DAM','HELL','PORN','SUCK','KILL','DIE']
JS="""(async(BAD)=>{const out=[];const sl=ms=>new Promise(r=>setTimeout(r,ms));const D=[[0,1],[1,0],[1,1],[-1,1],[0,-1],[-1,0],[-1,-1],[1,-1]];
for(const id of ['p13','p14','p15','p16','p18','p21','p23']){const P=pzGet(id);S.pzL=S.pzL||{};S.pzL[id]=1;go('bulmaca');pzOpen(id);await sl(30);const B=pzBuild(P);
 const cells0=document.querySelectorAll('.wsc').length;
 for(const s of B.sol){const a=s.cells[0],b=s.cells[s.cells.length-1];wsTap(a[0],a[1]);wsTap(b[0],b[1]);await sl(5)}
 await sl(40);const z=V.pzs;const bad=[];const N=B.N,g=B.g;
 BAD.forEach(w=>{for(let r=0;r<N;r++)for(let k=0;k<N;k++)for(const [dr,dc] of D){let ok=true;for(let i=0;i<w.length;i++){const rr=r+dr*i,cc=k+dc*i;if(rr<0||cc<0||rr>=N||cc>=N||g[rr][cc]!=w[i]){ok=false;break}}if(ok)bad.push(w)}});
 out.push(id+' cells '+cells0+' done '+(z&&z.done)+' score '+(z&&z.score)+' best '+JSON.stringify((S.pz||{})[id])+' bad '+bad.join(','));V.pzs=null}
return out})"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await (await b.new_context(viewport={'width':390,'height':844})).new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto(URL);await pg.wait_for_timeout(1100)
        await pg.evaluate("(document.getElementById('splash')||{remove(){}}).remove()");await pg.get_by_text('Tek başıma kullanacağım').click();await pg.wait_for_timeout(300)
        R=await pg.evaluate(JS+"("+str(BAD)+")")
        print('\n'.join(R));print('ERRS',errs)
        if shot:
            await pg.evaluate("document.querySelectorAll('.fx-cele,.fx-xp,.conf,#toast').forEach(e=>e.remove());const st=document.createElement('style');st.textContent='.conf,#toast,.fx-cele,.fx-xp{display:none!important}main,main>*{animation:none!important}';document.head.appendChild(st);go('bulmaca')");await pg.wait_for_timeout(300);await pg.screenshot(path='/tmp/pz1.png')
            await pg.evaluate("pzOpen('p16');const B=pzBuild(pzGet('p16'));[0,1,2].forEach(i=>{const s=B.sol[i];wsTap(s.cells[0][0],s.cells[0][1]);wsTap(s.cells[s.cells.length-1][0],s.cells[s.cells.length-1][1])})");await pg.wait_for_timeout(300);await pg.screenshot(path='/tmp/pz2.png')
            from PIL import Image
            a=Image.open('/tmp/pz1.png');c=Image.open('/tmp/pz2.png');sh=Image.new('RGB',(a.width*2+30,a.height+20),(128,128,138));sh.paste(a,(10,10));sh.paste(c,(a.width+20,10));sh.save(shot)
        await b.close()
asyncio.run(main())
