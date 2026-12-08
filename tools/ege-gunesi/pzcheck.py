import asyncio,sys,json
from playwright.async_api import async_playwright
URL='file://'+sys.argv[1]
JS="""(()=>{const out=[];const D=[[0,1],[1,0],[1,1],[-1,1],[0,-1],[-1,0],[-1,-1],[1,-1]];
PUZZLES.filter(P=>P.k=='ws').forEach(P=>{const B=pzBuild(P),N=B.N,g=B.g;const miss=B.sol.filter(x=>!x).length;const W=pzWords(P);const cnt={};
 W.forEach(it=>{let c=0;for(let r=0;r<N;r++)for(let k=0;k<N;k++)for(const [dr,dc] of D){let ok=true;for(let i=0;i<it.w.length;i++){const rr=r+dr*i,cc=k+dc*i;if(rr<0||cc<0||rr>=N||cc>=N||g[rr][cc]!=it.w[i]){ok=false;break}}if(ok)c++}cnt[it.w]=c});
 const dup=Object.entries(cnt).filter(([w,c])=>c!=1);
 // kelimenin içinde başka listedeki kelime var mı (ör. SUN ⊂ SUNNY)
 const sub=[];W.forEach(a=>W.forEach(b=>{if(a!==b&&(b.w.includes(a.w)||b.w.includes(a.w.split('').reverse().join(''))))sub.push(a.w+'⊂'+b.w)}));
 out.push({id:P.id,t:P.t,N,words:W.length,miss,dup,sub,grid:g.map(r=>r.join('')).join('/')})});
 return out})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto(URL);await pg.wait_for_timeout(1000)
        R=await pg.evaluate(JS)
        for r in R: print(r['id'],r['t'],'N',r['N'],'words',r['words'],'miss',r['miss'],'dup',r['dup'],'sub',r['sub']);
        if len(sys.argv)>2:
            for r in R:
                if r['id'] in sys.argv[2].split(','): print(r['id']);print('\n'.join(' '.join(x) for x in r['grid'].split('/')))
        print('n',len(R),'ERRS',errs);await b.close()
asyncio.run(main())
