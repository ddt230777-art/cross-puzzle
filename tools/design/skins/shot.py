import sys
from playwright.sync_api import sync_playwright
out=sys.argv[1]; kinds=sys.argv[2] if len(sys.argv)>2 else 'cat,dog,owl,peng'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':760,'height':400},device_scale_factor=2); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file:///home/claude/design/skins/sheet.html?'+(sys.argv[3] if len(sys.argv)>3 else '')+'#'+kinds); pg.wait_for_timeout(400)
    pg.screenshot(path=out,full_page=True); print(out,errs); b.close()
