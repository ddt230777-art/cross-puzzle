"""삼각형 뒤집기: 실제 게임 판(구슬 10개 단계)을 찍어서 카드 그림으로 사용"""
from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width':420,'height':900}, device_scale_factor=3)
    pg.goto('http://localhost:8766/index.html'); pg.evaluate("localStorage.setItem('stonePuzzle',JSON.stringify({t:{unlocked:4}}))"); pg.reload(); pg.wait_for_timeout(600)
    pg.click('[data-play=tri]'); pg.wait_for_function("document.getElementById('tMsg').textContent.startsWith('구슬을 눌러')", timeout=20000); pg.wait_for_timeout(500)
    pg.evaluate("document.getElementById('tutHand')&&(document.getElementById('tutHand').style.display='none')")
    pg.evaluate("""(()=>{const C=['#d6336c','#2f6bd8','#e8a110','#7b4fd6','#e5602a','#b8338f','#8b5a3a','#2f6bd8','#d6336c','#e8a110'];
      [...document.querySelectorAll('#tboard .tcoin')].sort((a,b)=>{const A=a.getBoundingClientRect(),B=b.getBoundingClientRect();return (A.top-B.top)||(A.left-B.left)}).forEach((e,i)=>e.style.setProperty('--c',C[i]))})()""")
    pg.wait_for_timeout(200)
    rs = pg.evaluate("[...document.querySelectorAll('#tboard .tcoin')].map(e=>{const r=e.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]})")
    x0=min(r[0] for r in rs); y0=min(r[1] for r in rs); x1=max(r[2] for r in rs); y1=max(r[3] for r in rs)
    cx=(x0+x1)/2; cy=(y0+y1)/2; half=max(x1-x0,y1-y0)/2+22
    pg.screenshot(path='/tmp/play/t_full.png')
    im=Image.open('/tmp/play/t_full.png'); S=3
    im.crop((int((cx-half)*S),int((cy-half)*S),int((cx+half)*S),int((cy+half)*S))).save('/tmp/play/t_hero.png')
    print(len(rs), round(half*2))
