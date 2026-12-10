"""펭귄 점프를 슬로모션으로 여러 장 찍기: 한 칸 점프(W 0→1) 다음 뛰어넘기(B 2→0)"""
import sys, base64
from playwright.sync_api import sync_playwright
from PIL import Image
import io
def grab(pg):
    url = pg.evaluate("F3dbg.r.domElement.toDataURL('image/png')"); return Image.open(io.BytesIO(base64.b64decode(url.split(',')[1]))).convert('RGB')
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg = b.new_page(viewport={'width':700,'height':1400}); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('http://localhost:8780/render.html'); pg.wait_for_function("window.F3dbg", timeout=30000)
    pg.evaluate("""(()=>{const D=F3dbg;F3.mount(document.getElementById('f'));F3.setChar('peng');F3.sync(['W','.','B'],1,[],null,true);
      setTimeout(()=>{const mid=D.posOf(1,0),c=D.c;c.fov=30;c.position.set(mid.x,4.4,mid.z+8.2);c.lookAt(mid.x,.9,mid.z-.6);c.updateProjectionMatrix();},800)})()""")
    pg.wait_for_timeout(2000); print('ready', flush=True)
    frames = []
    for name, js in [("step", "F3.hop(0,1,{});0"), ("jump", "F3.hop(2,0,{});0")]:
        pg.evaluate("gsap.globalTimeline.timeScale(0.08);0")
        pg.evaluate(js)
        for k in range(8):
            pg.wait_for_timeout(1500 if name == "jump" else 1000)
            frames.append(grab(pg).crop((40, 40, 600, 600)).resize((280, 280))); print(name, k, flush=True)
        pg.evaluate("gsap.globalTimeline.timeScale(1);0"); pg.wait_for_timeout(1800)
    W = 4; out = Image.new('RGB', (280 * W, 280 * ((len(frames) + W - 1) // W)), 'white')
    for i, f in enumerate(frames): out.paste(f, ((i % W) * 280, (i // W) * 280))
    out.save(sys.argv[1]); print('frames', len(frames), errs)
