import asyncio, sys
from playwright.async_api import async_playwright
KEYS = sys.argv[1].split(',')
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg = await b.new_page(viewport={'width':1100,'height':800}); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)[:300]))
        await pg.goto('http://localhost:8765/index.html?pc=1'); await pg.wait_for_selector('#play', state='visible', timeout=500000)
        await pg.click('#play', no_wait_after=True, timeout=300000); await pg.wait_for_timeout(4000)
        await pg.evaluate("document.getElementById('modal').style.display='none'"); await pg.evaluate('__g.closeModal()')
        await pg.evaluate("""(()=>{__g.world.hour=13; __g.teleport(-3,6); __g.player.hp=9999; for(const z of __g.zombies){ if(Math.hypot(z.pos.x+3,z.pos.z-6)<14 && !z.dead){ z.pos.set(60,0,60);} } const z=__g.zombies.find(z=>!z.sleep&&!z.tapon&&!z.feed&&!z.corpse&&!z.dead); z.pos.set(-1.2,0,6.2); z.state='wander'; z.tgt=[-1.2,6.2]; z.t=999; z.see=0; z.ear=0; window.CZ=z;})()""")
        for k in KEYS:
            for j,f in enumerate([0.05,0.3,0.55,0.8,0.97]):
                await pg.evaluate(f"(()=>{{window.__CLIPZ={{z:CZ,k:'{k}',f:{f},ry:-0.6}}; CZ.pos.set(-1.2,0,6.2)}})()"); await pg.wait_for_timeout(350)
                xy = await pg.evaluate("(()=>{const v=CZ.obj.position.clone(); v.y+=0.8; v.project(__cam); return [(v.x+1)/2*innerWidth,(1-v.y)/2*innerHeight]})()")
                x,y = int(xy[0]),int(xy[1])
                await pg.screenshot(path=f'c_{k}_{j}.png', clip={'x':max(0,x-110),'y':max(0,y-110),'width':220,'height':220})
        print('ERRS', errs[:3]); await b.close()
asyncio.run(main())
