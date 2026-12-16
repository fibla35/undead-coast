import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg = await b.new_page(viewport={'width':1100,'height':800}); errs=[]; pg.on('pageerror', lambda e: errs.append((str(e)+str(e.stack))[:400]))
        await pg.goto('http://localhost:8765/index.html?pc=1'); await pg.wait_for_selector('#play', state='visible', timeout=500000)
        await pg.click('#play', no_wait_after=True, timeout=300000); await pg.wait_for_timeout(4000)
        await pg.evaluate("document.getElementById('modal').style.display='none'"); await pg.evaluate('__g.closeModal()')
        print('fake', await pg.evaluate("__g.zombies.filter(z=>z.sleep==='fake').length"), 'mx', await pg.evaluate("__g.zombies.map(z=>!!(z.obj.userData.mesh&&z.obj.userData.mesh.userData.rdir)).filter(x=>x).length"))
        await pg.evaluate("""(()=>{__g.world.hour=13; __g.teleport(-3,6); const z=__g.zombies.find(z=>!z.sleep&&!z.tapon); window.ZT=z; z.pos.set(-1.8,0,6); z.state='wander'; z.tgt=[-1.8,6]; z.t=99; z.hp=99; z.dir=-Math.PI/2; __g.player.dir=Math.PI/2;})()""")
        await pg.wait_for_timeout(800)
        for i in range(3):
            await pg.evaluate("(()=>{const z=ZT,dx=z.pos.x-__g.player.pos.x,dz=z.pos.z-__g.player.pos.z,d=Math.hypot(dx,dz); __g.hitZ ? __g.hitZ(z,dx,dz,d,1,0.1) : (z.hp-=1)})()"); await pg.wait_for_timeout(300)
        await pg.screenshot(path='zt_0.png')
        await pg.evaluate("(()=>{const z=ZT; z.hp=0.5; z.pos.set(-1.8,0,6); z.down=z.downT=2.6})()")
        for i,t in enumerate([350,500,900,700]):
            await pg.wait_for_timeout(t); await pg.screenshot(path=f'zt_{i+1}.png')
        await pg.evaluate("(()=>{const z=ZT; z.down=0; z.dead=0.001; z.hp=0;})()")
        for i,t in enumerate([300,500,1400]):
            await pg.wait_for_timeout(t); await pg.screenshot(path=f'zt_{i+5}.png')
        print(await pg.evaluate('[__BLOOD.dec.length, __BLOOD.dec.slice(-3).map(m=>[m.position.x.toFixed(2),m.position.y.toFixed(3),m.position.z.toFixed(2),m.scale.x.toFixed(2),m.visible, !!m.parent])]')); print('ERRS', errs[:3]); await b.close()
asyncio.run(main())
