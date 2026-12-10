"""흑백 교대(냥이돌 2x2)와 삼각형(실제 판 화면 일부)을 카드 그림으로 렌더링"""
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width':700,'height':900}, device_scale_factor=1)
    pg.goto('http://localhost:8766/index.html'); pg.wait_for_timeout(800)
    # 1) 냥이돌 2x2 (흑·백 번갈아) — 게임 속 stoneChar SVG 그대로
    pg.evaluate("""(()=>{
      const box=document.createElement('div');box.id='artStone';
      box.style.cssText='position:fixed;left:0;top:0;width:640px;height:640px;z-index:9999;background:transparent';
      const P=[['B',0,40,30,-8],['W',2,330,40,7],['W',4,30,320,-5],['B',3,320,310,6]];
      box.innerHTML=P.map(([v,i,x,y,r])=>`<div style="position:absolute;left:${x}px;top:${y}px;width:290px;height:290px;transform:rotate(${r}deg);filter:drop-shadow(0 14px 10px rgba(40,30,20,.35))">${stoneChar('cat',v,i)}</div>`).join('');
      [...document.body.children].forEach(c=>c.style.visibility='hidden');document.documentElement.style.background='transparent';document.body.style.background='transparent';document.body.appendChild(box);box.style.visibility='visible';
      box.querySelectorAll('svg').forEach(s=>{s.style.width='100%';s.style.height='100%';s.style.overflow='visible'});
      box.querySelectorAll('.body,.eyes,.ear-l,.ear-r').forEach(e=>e.style.animation='none');
    })()""")
    pg.wait_for_timeout(300)
    pg.locator('#artStone').screenshot(path='/tmp/play/s_hero.png', omit_background=True)
    print('stone ok')
