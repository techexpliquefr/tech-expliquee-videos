import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1920})
    for k in sys.argv[1:]:
        pg.goto(f'file:///home/claude/te/pages/c2_{k}.html');pg.wait_for_timeout(400)
        pg.screenshot(path=f'/home/claude/te/covers2/{k}.png')
    b.close()
