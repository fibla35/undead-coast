import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        pg = await b.new_page(); errs=[]; pg.on('pageerror', lambda e: errs.append((str(e)+' | '+str(e.stack))[:700])); pg.on('console', lambda m: m.type=='error' and errs.append(m.text[:300]))
        await pg.goto('http://localhost:8765/index.html?pc=1'); await pg.wait_for_timeout(40000)
        print(errs[:6]); await b.close()
asyncio.run(main())
