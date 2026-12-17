"""게임 파일에서 돌 캐릭터 함수·그라데이션·CSS를 뽑아 미리보기 시트 HTML을 만듦 (실제 게임 코드 그대로 렌더). ?new = new.js 시안"""
import re
src=open('/home/claude/stone-game/index.html').read()
defs=src[src.index('<svg'):src.index('</svg>')+6]
css=re.search(r'<style>(.*?)</style>',src,re.S).group(1)
a=src.index('function stoneChar(kind,v,i){'); b=src.index('function slimeSVG(')
fn=src[a:b]+open('new.js').read()+'\nconst _old=stoneChar;stoneChar=(k,v,i)=>(location.search.includes("new")&&k!=="cat"&&typeof stoneChar2!=="undefined")?stoneChar2(k,v,i):_old(k,v,i);'
EX=open('extra_defs.svg').read()
html=f'''<!doctype html><meta charset=utf-8><style>{css}
body{{background:#eaf6f3;margin:0;padding:12px;font:12px sans-serif}} .row{{display:flex;gap:6px;align-items:center;margin:4px 0}} .big svg{{width:110px;height:110px}} .sm svg{{width:44px;height:44px}} .lab{{width:60px}}
.wood{{background:#d9b98a;border-radius:10px;padding:6px}}</style>{defs}{EX}<div id=out></div><script>{fn}
const out=document.getElementById('out');const kinds=(location.hash.slice(1)||'cat,dog,owl,peng').split(',');
for(const k of kinds){{for(const v of ['B','W']){{let h='<div class="row big"><span class=lab>'+k+' '+v+'</span>';for(let i=0;i<6;i++)h+=stoneChar(k,v,i);out.insertAdjacentHTML('beforeend',h+'</div>')}}
 let s='<div class="row sm wood"><span class=lab>board</span>';for(let i=0;i<8;i++)s+=stoneChar(k,i%2?'W':'B',i);out.insertAdjacentHTML('beforeend',s+'</div>')}}
document.querySelectorAll('.body,.ear-l,.ear-r,.wing-l,.wing-r,.eyes,.tail,.head').forEach(e=>e.style.animation='none');
</script>'''
open('sheet.html','w').write(html)
