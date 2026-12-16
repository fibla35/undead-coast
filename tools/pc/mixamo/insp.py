import asyncio, json, os, sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        pg = await b.new_page(); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8795/insp.html'); await pg.wait_for_function('window.ready')
        for f in sys.argv[1:]:
            try: print(f, json.dumps(await pg.evaluate(f"info({json.dumps(f)})")))
            except Exception as e: print(f, 'ERR', str(e)[:200])
        print(errs[:3]); await b.close()
asyncio.run(main())
