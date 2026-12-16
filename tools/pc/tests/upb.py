import asyncio, base64
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg = await b.new_page(viewport={'width':1100,'height':800}); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        await pg.goto('http://localhost:8765/index.html?pc=1'); await pg.wait_for_selector('#play', state='visible', timeout=500000)
        await pg.click('#play', no_wait_after=True, timeout=300000); await pg.wait_for_timeout(4000)
        await pg.evaluate("document.getElementById('modal').style.display='none'"); await pg.evaluate('__g.closeModal()')
        for i,(n,rs) in enumerate([('Casa encalada','pu1'),('Casa de piedra','pu2'),('Ayuntamiento','pu3')]):
            await pg.evaluate(f"(()=>{{const b=__g.buildings.find(b=>b.name==='{n}'); const s=__PCXS.find(s=>s.kind==='Subir la escalera'&&s.x>b.x0&&s.x<b.x1&&s.z>b.z0&&s.z<b.z1); s.secret.reuse(); __g.world.hour=13;}})()"); await pg.wait_for_timeout(1500)
            await pg.evaluate(f"(()=>{{const b=__g.buildings.find(b=>b.name==='{n}'); __g.player.pos.x=b.x0+3.2; __g.player.pos.z=b.z1-2.9;}})()"); await pg.wait_for_timeout(2500)
            print(await pg.evaluate(f"(()=>{{const b=__g.buildings.find(b=>b.name==='{n}'); const s=__PS.filter(s=>/cama_doble|mesita/.test(s.key)&&s.parent===b.upG).map(s=>[s.key,!!s.holder,s.holder&&s.holder.visible,s.x,s.z,s.w,s.d]); return [s, b.upG.visible, b.upG.children.length, __g.player.pos.y, b.x0,b.z1, __g.player.pos.x, __g.player.pos.z]}})()")); await pg.screenshot(path=f"upb_{i}.png")
            await pg.evaluate(f"(()=>{{const s=__PCXS.find(s=>s.kind==='Bajar la escalera'&&s.roof==='{rs}'); s.secret.reuse()}})()"); await pg.wait_for_timeout(800)
        print('ERRS', errs[:3]); await b.close()
asyncio.run(main())
