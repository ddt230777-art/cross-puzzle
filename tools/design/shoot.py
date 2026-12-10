"""실제 게임 3D 모듈(하노이·개구리)로 카드 그림을 렌더링: 원하는 상태·카메라를 잡고 투명 배경 PNG로 저장"""
import sys, base64, json
from playwright.sync_api import sync_playwright
JS = sys.argv[1]; OUT = sys.argv[2]; WHICH = sys.argv[3] if len(sys.argv) > 3 else "h"
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg = b.new_page(viewport={'width':700,'height':1400}, device_scale_factor=1)
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('http://localhost:8780/render.html'); pg.wait_for_function("window.H3dbg && window.F3dbg", timeout=30000)
    pg.evaluate(open(JS).read())
    pg.wait_for_timeout(2500)
    url = pg.evaluate(f"(window.{'H3' if WHICH=='h' else 'F3'}dbg).r.domElement.toDataURL('image/png')")
    open(OUT, 'wb').write(base64.b64decode(url.split(',')[1]))
    print('saved', OUT, errs)
