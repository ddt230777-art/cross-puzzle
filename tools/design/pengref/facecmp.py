import sys, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
import matplotlib.colors as mc
P = sys.argv[1]
ref = Image.open('ref.png').convert('RGB').resize((1056,561), Image.LANCZOS)
a = np.asarray(ref).astype(float)/255; hsv = mc.rgb_to_hsv(a); h,s,v = hsv[...,0]*360, hsv[...,1], hsv[...,2]
YY,XX = np.mgrid[0:561,0:1056]
idc = np.asarray(Image.open(P+'_id.png')).astype(int)
def near(rgb,tol=60): return (np.abs(idc[...,:3]-np.array(rgb)).sum(-1)<tol)&(idc[...,3]>200)
mine_white = near((0,255,0),200) | near((0,0,255),200) | (((idc[...,1]>120)|(idc[...,2]>120)) & (idc[...,0]<120) & (idc[...,3]>200))
mine_eye = near((255,0,255)); mine_beak = near((255,128,0)) & (YY<300)
# reference white
refw = np.zeros((561,1056),bool)
refw |= (XX<528)&(v>.80)&(s<.22)&(YY>90)&(YY<470)&(XX>140)&(XX<430)
refw |= (XX>=528)&(v>.82)&(s<.14)&(YY>90)&(YY<475)&(XX>560)&(XX<900)
refw = ndi.binary_fill_holes(ndi.binary_opening(refw, iterations=2))
lab,n = ndi.label(refw); sz = ndi.sum(refw,lab,range(1,n+1)); keep=[i+1 for i in np.argsort(-sz)[:2]]; refw = np.isin(lab,keep)
out = ref.copy(); d = ImageDraw.Draw(out)
for m,col in [(refw,(255,200,0)),(mine_white,(0,200,255))]:
    e = m & ~ndi.binary_erosion(m, iterations=2)
    arr = np.asarray(out).copy(); arr[e] = col; out = Image.fromarray(arr); d = ImageDraw.Draw(out)
for m,col in [(mine_eye,(255,0,255)),(mine_beak,(0,160,0))]:
    lab,n = ndi.label(m)
    for i in range(1,n+1):
        ys,xs = np.where(lab==i)
        if len(xs)>20: d.rectangle([xs.min(),ys.min(),xs.max(),ys.max()], outline=col, width=2)
out.save(P+'_face.png'); print('ok')
