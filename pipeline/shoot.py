#!/usr/bin/env python3
"""shoot.py page.html out_prefix t1 t2 ...  -> captures JPEG ; ou --video page.html out.mp4 [fps]"""
import sys, subprocess, asyncio
from playwright.async_api import async_playwright

async def main():
    a = sys.argv[1:]
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--disable-gpu', '--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        if a[0] == '--video':
            page, out = a[1], a[2]; fps = int(a[3]) if len(a) > 3 else 30
            await pg.goto('file://' + page); await pg.wait_for_function('window.READY')
            await pg.evaluate('document.fonts.ready')
            total = await pg.evaluate('+document.body.dataset.total')
            n = int(total * fps + 0.5)
            ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(fps), '-c:v', 'mjpeg', '-i', '-',
                                   '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', str(fps), out], stdin=subprocess.PIPE)
            for i in range(n):
                await pg.evaluate(f'render({i / fps})')
                ff.stdin.write(await pg.screenshot(type='jpeg', quality=92))
            ff.stdin.close(); ff.wait(); print('ok', n, ff.returncode)
        else:
            page, pre = a[0], a[1]
            await pg.goto('file://' + page); await pg.wait_for_function('window.READY')
            await pg.evaluate('document.fonts.ready')
            for t in a[2:]:
                await pg.evaluate(f'render({t})')
                await pg.screenshot(path=f'{pre}_{t}.jpg', type='jpeg', quality=85)
        await b.close()
asyncio.run(main())
