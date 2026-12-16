import asyncio, json, sys, glob, os
from playwright.async_api import async_playwright
FILES = {'idle':'in/Idle.fbx'}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        pg = await b.new_page(); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8795/ext.html'); await pg.wait_for_function('window.ready')
        res = {}
        for k,f in FILES.items():
            try: r = await pg.evaluate(f"extract({json.dumps(f)})"); res[k]=r; print(k, r['dur'], r['N'], len(r['q']))
            except Exception as e: print(k,'ERR',str(e)[:150])
        json.dump(res, open('anims3.json','w'), separators=(',',':')); print('bytes', os.path.getsize('anims3.json'), errs[:3]); await b.close()
asyncio.run(main())
