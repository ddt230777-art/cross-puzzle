"""참고 이미지 부위별 중앙값 색 vs 내 렌더(ID 마스크) → 바탕색을 선형공간 비율로 보정"""
import sys, json, re, numpy as np, matplotlib.colors as mc
from PIL import Image
from scipy import ndimage as ndi
P = sys.argv[1]; APPLY = '--apply' in sys.argv; DAMP = .8
a = np.asarray(Image.open('ref.png').convert('RGB')).astype(float)/255; H_,W_,_ = a.shape
hsv = mc.rgb_to_hsv(a); h,s,v = hsv[...,0]*360, hsv[...,1], hsv[...,2]; YY,XX = np.mgrid[0:H_,0:W_]; r,g,b = a[...,0],a[...,1],a[...,2]
N = XX<176; B = ~N
red = ((h<14)|(h>350))&(s>.35)&(v>.45)
ref = {
 'W_body': N&(h>185)&(h<260)&(s>.1)&(v<.55)&(v>.12),
 'W_belly': N&(v>.70)&(s<.25)&(h>20)&(h<65)&(YY>35)&(YY<155)&(XX>48)&(XX<140),
 'W_eye': N&(v<.21)&(YY>48)&(YY<72)&(XX>62)&(XX<132),
 'W_beak': N&(h>22)&(h<42)&(s>.45)&(v>.45)&(YY>55)&(YY<80)&(XX>88)&(XX<120),
 'W_feet': N&(h>22)&(h<42)&(s>.45)&(v>.45)&(YY>140),
 'W_yellow': N&(h>38)&(h<58)&(s>.38)&(v>.45)&(YY<80),
 'W_red': N&red&(YY<45),
 'B_body': B&(h>170)&(h<215)&(s>.15)&(v>.38)&(v<.95),
 'B_belly': B&(v>.76)&(s<.16)&(b>=r-.01)&(YY>35)&(YY<158)&(XX>190)&(XX<300),
 'B_eye': B&(v<.21)&(YY>48)&(YY<72),
 'B_beak': B&(h>22)&(h<42)&(s>.45)&(v>.45)&(YY>55)&(YY<80)&(XX>215)&(XX<250),
 'B_feet': B&(h>22)&(h<42)&(s>.45)&(v>.45)&(YY>140),
 'B_bow': B&red&(YY<45),
}
lin = lambda c: np.where(c<=.04045, c/12.92, ((c+.055)/1.055)**2.4)
srgb = lambda l: np.where(l<=.0031308, l*12.92, 1.055*np.power(np.clip(l,0,1),1/2.4)-.055)
hx = lambda c: '#%02x%02x%02x' % tuple(np.clip(np.round(np.asarray(c)*255),0,255).astype(int))
px = lambda hh: np.array([int(hh[i:i+2],16) for i in (1,3,5)])/255
refmed = {k: np.median(a[m],0) for k,m in ref.items()}
mine = json.load(open(P+'_colors.json'))
src = open('peng_block.js').read()
def get(name):
    if name in ('W_body','W_belly','B_body','B_belly'):
        t, f = name.split('_'); return re.search(rf'{t}: {{ body: "(#\w+)", belly: "(#\w+)"', src).group(1 if f=='body' else 2)
    key = {'eye':'eye','beak':'beak','yellow':'yel','red':'red','bow':'bow'}[name.split('_')[1]]
    return re.search(rf'\b{key}: "(#\w+)"', src).group(1)
new = {}
print(f"{'part':9s} {'ref':8s} {'mine':8s} {'base':8s} -> new")
groups = {}
for k in ref:
    if k not in mine: continue
    if k.endswith('_feet'): continue
    groups.setdefault(k.split('_')[1] if k.split('_')[1] in ('beak','eye') else k, []).append(k)
for key, ks in groups.items():
    k0 = ks[0]; base = px(get(k0))
    ratio = np.mean([lin(refmed[k])/np.maximum(lin(px(mine[k])),1e-4) for k in ks],0)
    nb = srgb(np.clip(lin(base)*ratio**DAMP,0,1)); new[k0] = hx(nb)
    for k in ks: print(f"{k:9s} {hx(refmed[k])} {mine[k]} {get(k)} -> {hx(nb)}   ratio {np.round(ratio,3)}")
json.dump({k:hx(v) for k,v in refmed.items()}, open('ref_parts.json','w'), indent=1)
if APPLY:
    for k,nv in new.items():
        old = get(k)
        if k in ('W_body','W_belly','B_body','B_belly'):
            t,f = k.split('_'); pat = rf'({t}: {{ body: ")(#\w+)(", belly: ")(#\w+)(")'
            src = re.sub(pat, (lambda m: m.group(1)+(nv if f=='body' else m.group(2))+m.group(3)+(nv if f=='belly' else m.group(4))+m.group(5)), src, count=1)
        else:
            key = {'eye':'eye','beak':'beak','yellow':'yel','red':'red','bow':'bow'}[k.split('_')[1]]
            src = re.sub(rf'(\b{key}: ")(#\w+)(")', lambda m: m.group(1)+nv+m.group(3), src, count=1)
    open('peng_block.js','w').write(src); print('applied')
