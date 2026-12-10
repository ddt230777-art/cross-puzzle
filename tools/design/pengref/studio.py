"""펭귄 스튜디오 렌더 → 참고 이미지와 나란히/겹쳐 비교 + 부위별 색 비교
사용: python3 studio.py [출력접두어]"""
import sys, base64, io, json
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from playwright.sync_api import sync_playwright
OUT = sys.argv[1] if len(sys.argv) > 1 else 'cmp'
D = '/home/claude/design/pengref/'
REF = Image.open(D + 'ref.png').convert('RGB')
# 참고 이미지 속 몸통(머리 꼭대기~바닥) 자리 (1배 픽셀): 가운데 x, 꼭대기 y, 바닥 y, 몸 회전(도)
REFPOS = {'W': dict(cx=88.0, top=15, bot=158, yaw=15), 'B': dict(cx=242.5, top=13, bot=160, yaw=-12.7)}
def du(url): return Image.open(io.BytesIO(base64.b64decode(url.split(',')[1])))
res = {}
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
    pg = b.new_page(viewport={'width': 700, 'height': 1400}, device_scale_factor=1)
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('http://localhost:8780/render.html'); pg.wait_for_function("window.H3dbg && window.F3dbg", timeout=30000)
    pg.evaluate(open(D + 'studio.js').read() + ';0')
    for v in 'WB':
        out = pg.evaluate("o => window.__studio(o)", dict(v=v, w=900, h=900, yaw=REFPOS[v]['yaw'] * np.pi / 180, fov=20, elev=float(__import__('os').environ.get('ELEV','4')), dist=3.6))
        res[v] = (du(out['normal']).convert('RGBA'), du(out['id']).convert('RGBA'))
    print('page errors:', errs)
    b.close()
canvas = Image.new('RGB', (352 * 3, 187 * 3), (254, 247, 229))
alpha_all = Image.new('L', canvas.size, 0)
idcanvas = Image.new('RGBA', canvas.size, (0, 0, 0, 0))
for v in 'WB':
    nrm, idm = res[v]; ida = np.asarray(idm).astype(int)
    body = (ida[..., 3] > 200) & (((ida[..., 0] > 200) & (ida[..., 1] < 60) & (ida[..., 2] < 60)) | ((ida[..., 1] > 200) & (ida[..., 0] < 60) & (ida[..., 2] < 60)) | ((ida[..., 2] > 200) & (ida[..., 0] < 60) & (ida[..., 1] < 60)))
    # 몸통 메시(텍스처)만: 빨강/초록/파랑 ID. 날개도 빨강이라 섞이므로 세로 범위는 가운데 열로 잼
    ys, xs = np.where(body)
    cxpix = int(np.median(xs)); col = np.where(body[:, max(0, cxpix - 3):cxpix + 4].any(1))[0]
    top, bot = col.min(), col.max()
    rp = REFPOS[v]; k = 3 * (rp['bot'] - rp['top']) / (bot - top)
    W2, H2 = int(nrm.width * k), int(nrm.height * k)
    nrm2 = nrm.resize((W2, H2), Image.LANCZOS); id2 = idm.resize((W2, H2), Image.NEAREST)
    # 몸통 좌우 가운데(눈높이 아래 몸 너비의 가운데)를 맞춤
    row = int((top + bot) * 0.5); xs_row = np.where(body[row])[0]; bcx = (xs_row.min() + xs_row.max()) / 2
    ox = int(rp['cx'] * 3 - bcx * k); oy = int(rp['top'] * 3 - top * k)
    canvas.paste(nrm2, (ox, oy), nrm2); idcanvas.paste(id2, (ox, oy), id2)
    alpha_all.paste(nrm2.split()[3].point(lambda a: 255 if a > 128 else 0), (ox, oy), nrm2.split()[3].point(lambda a: 255 if a > 128 else 0))
canvas.save(D + OUT + '_mine.png'); idcanvas.save(D + OUT + '_id.png')
ref3 = REF.resize((352 * 3, 187 * 3), Image.LANCZOS)
sbs = Image.new('RGB', (352 * 3, 187 * 6 + 10), 'white'); sbs.paste(ref3, (0, 0)); sbs.paste(canvas, (0, 187 * 3 + 10)); sbs.save(D + OUT + '_sbs.png')
# 겹쳐 보기: 참고 이미지 위에 내 실루엣 테두리(자홍)
edge = alpha_all.filter(ImageFilter.FIND_EDGES).point(lambda a: 255 if a > 40 else 0)
ov = ref3.copy(); ov.paste(Image.new('RGB', ov.size, (255, 0, 255)), (0, 0), edge); ov.save(D + OUT + '_overlay.png')
# 부위별 색 비교 (내 렌더: ID로 부위 고름 / 참고: regions_ref.json)
mine = np.asarray(canvas).astype(int); idc = np.asarray(idcanvas).astype(int)
def idmask(rgb, tol=40):
    d = np.abs(idc[..., :3] - np.array(rgb)).sum(-1); m = (d < tol) & (idc[..., 3] > 250)
    from scipy import ndimage as ndi
    return ndi.binary_erosion(m, iterations=2)
half = np.zeros(mine.shape[:2], bool)
out = {}
for v, xs in [('W', slice(0, 528)), ('B', slice(528, 1056))]:
    hm = np.zeros(mine.shape[:2], bool); hm[:, xs] = True
    for name, rgb in [('body', (255, 0, 0)), ('belly', (0, 255, 0)), ('eye', (255, 0, 255)), ('orange', (255, 128, 0)), ('yellow', (255, 255, 0)), ('red', (0, 255, 255)), ('bow', (128, 0, 255))]:
        m = idmask(rgb) & hm
        if name == 'orange':
            yy = np.mgrid[0:m.shape[0], 0:m.shape[1]][0]
            for nm2, mm in [('beak', m & (yy < 300)), ('feet', m & (yy >= 300))]:
                if mm.sum() > 30: out[f'{v}_{nm2}'] = '#%02x%02x%02x' % tuple(np.median(mine[mm], 0).astype(int))
            continue
        if m.sum() > 30: out[f'{v}_{name}'] = '#%02x%02x%02x' % tuple(np.median(mine[m], 0).astype(int))
json.dump(out, open(D + OUT + '_colors.json', 'w'), indent=1)
print(json.dumps(out, indent=1))
