"""index.html의 3D 모듈로 렌더링용 페이지(render.html) 다시 만들기"""
import re
s=open('/home/claude/stone-game/index.html').read()
mods=re.findall(r'<script type="module">([\s\S]*?)</script>',s)
h=[m for m in mods if 'window.H3 =' in m][0]; f=[m for m in mods if 'window.F3 =' in m][0]
def patch(code,name,exp):
    a='renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });'
    assert code.count(a)==1; code=code.replace(a,'renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true });')
    code=code.replace('renderer.setPixelRatio(Math.min(Math.min(innerWidth, innerHeight) < 700 ? 1.5 : 2, window.devicePixelRatio || 1));','renderer.setPixelRatio(1);')
    return code+f'\nwindow.{name}dbg = {exp};\n'
h=patch(h,'H3','{ get r(){return renderer}, get s(){return scene}, get c(){return camera}, get root(){return root}, rings, get dims(){return dims}, THREE, PX }')
f=patch(f,'F3','{ get r(){return renderer}, get s(){return scene}, get c(){return camera}, get root(){return root}, get pads(){return pads}, get frogAt(){return frogAt}, THREE, posOf, faceY, makePenguin, PTEAM, PCOL, paintPenguin, P_TEX, hex3, get S(){return S} }')
html=f'''<!doctype html><html><head><meta charset="utf-8">
<script type="importmap">{{"imports":{{"three":"./lib/three/three.module.js","three/addons/":"./lib/three/addons/"}}}}</script>
<script src="./lib/gsap.min.js"></script>
<style>body{{margin:0;background:transparent}} .v{{width:640px;height:640px;position:relative}}</style></head><body>
<div class="v" id="h"></div><div class="v" id="f"></div>
<script type="module">{h}</script>
<script type="module">{f}</script>
</body></html>'''
open('/home/claude/design/r3/render.html','w').write(html)
print('render.html ok')
