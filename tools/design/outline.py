"""글꼴 글자를 벡터 도형(SVG path)으로 바꾸는 도구 — 로고·제목을 어느 기기에서나 똑같이 보이게 하려고 씀.
사용: python3 outline.py <fontsource 폴더> <weight> <문자열...>  → JSON (글자별 path, 폭)"""
import sys, json, glob, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

def build(folder, weight, text):
    files = sorted(glob.glob(os.path.join(folder, "files", f"*-{weight}-normal.woff2")))
    need = set(text) - {" "}
    out, upm, asc, desc = {}, None, None, None
    for f in files:
        if not need: break
        font = TTFont(f)
        cmap = font.getBestCmap()
        hit = [c for c in need if ord(c) in cmap]
        if not hit: continue
        gs = font.getGlyphSet()
        upm = font["head"].unitsPerEm; asc = font["hhea"].ascent; desc = font["hhea"].descent
        for c in hit:
            name = cmap[ord(c)]
            pen = SVGPathPen(gs)
            gs[name].draw(TransformPen(pen, (1, 0, 0, -1, 0, 0)))  # y축 뒤집기 (SVG는 아래가 +)
            out[c] = {"d": pen.getCommands(), "adv": gs[name].width}
            need.discard(c)
    if need: raise SystemExit("글자를 못 찾음: " + "".join(sorted(need)))
    # 공백 폭
    out[" "] = {"d": "", "adv": int(upm * 0.28)}
    return {"upm": upm, "asc": asc, "desc": desc, "glyphs": out}

if __name__ == "__main__":
    folder, weight, *texts = sys.argv[1:]
    print(json.dumps(build(folder, weight, "".join(texts)), ensure_ascii=False))
