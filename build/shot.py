import asyncio, sys
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        for name, w, h, full in (("desktop", 1440, 900, True), ("mobile", 390, 844, True)):
            pg = await b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
            await pg.goto("file:///home/claude/we-site/index.html")
            await pg.wait_for_timeout(3500)
            await pg.screenshot(path=f"/home/claude/we-site/build/shot-{name}.png", full_page=full)
        # obraz do podglądu w social media 1200x630
        pg = await b.new_page(viewport={"width": 1200, "height": 630})
        await pg.goto("file:///home/claude/we-site/index.html")
        await pg.wait_for_timeout(3500)
        await pg.screenshot(path="/home/claude/we-site/assets/og.png")
        await b.close()

asyncio.run(main())
