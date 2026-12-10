"""게임 제목 SVG — 사용자가 준 머리글 시안 방식(스티커 글자):
그림자 → 흰 바깥 테두리(글자 전체가 한 덩어리로 이어짐) → 짙은 먹색 테두리 → 단어별 채움(흰색 / 노랑 / 분홍) → 끝에 분홍 발바닥"""
import itertools
_uid = itertools.count()
FILLS = {  # 시안에서 뽑은 색 (위 → 아래로 살짝 진해짐)
    "white":  ("#ffffff", "#e8edf3"),
    "yellow": ("#ffe17a", "#f6c650"),
    "pink":   ("#ffb4ba", "#ee96a0"),
}
INK = "#36373d"

def paw(x, cy, size, uid):
    """분홍 발바닥 (흰 스티커 테두리 + 은은한 입체감)"""
    s = size / 100.0
    g = f'<g transform="translate({x:.0f},{cy:.0f}) rotate(14) scale({s:.3f})">'
    shapes = ['<ellipse cx="0" cy="18" rx="30" ry="25"/>',
              '<ellipse cx="-33" cy="-16" rx="12.5" ry="15" transform="rotate(-20 -33 -16)"/>',
              '<ellipse cx="-12" cy="-34" rx="12.5" ry="15" transform="rotate(-6 -12 -34)"/>',
              '<ellipse cx="12" cy="-34" rx="12.5" ry="15" transform="rotate(6 12 -34)"/>',
              '<ellipse cx="33" cy="-16" rx="12.5" ry="15" transform="rotate(20 33 -16)"/>']
    allp = "".join(shapes)
    return (g + f'<g transform="translate(0,6)" fill="#0d2240" stroke="#0d2240" stroke-width="16" stroke-linejoin="round" opacity=".18">{allp}</g>'
            + f'<g fill="#fff" stroke="#fff" stroke-width="16" stroke-linejoin="round">{allp}</g>'
            + f'<g fill="url(#pw{uid})">{allp}</g>'
            + '<ellipse cx="-9" cy="8" rx="11" ry="6" fill="#fff" opacity=".55" transform="rotate(-20 -9 8)"/>'
            + '<ellipse cx="-14" cy="-38" rx="4" ry="5" fill="#fff" opacity=".6"/><ellipse cx="10" cy="-38" rx="4" ry="5" fill="#fff" opacity=".6"/>'
            + '</g>')

def title_svg(font, words, *, with_paw=True, ink_w=104, white_w=210, shadow=46, word_gap=None, track=-12, label=None):
    """words: [(글자, 'white'|'yellow'|'pink'), ...]"""
    G = font["glyphs"]; uid = next(_uid)
    top, bottom = -800, 120
    word_gap = G[" "]["adv"] * 0.85 if word_gap is None else word_gap
    defs = []; glyph_uses = []; x = 0
    for wi, (wtext, fill) in enumerate(words):
        if wi: x += word_gap
        a, b = FILLS[fill]
        gid = f"tg{uid}_{wi}"
        defs.append(f'<linearGradient id="{gid}" x1="0" y1="{top}" x2="0" y2="{bottom}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{a}"/><stop offset=".55" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>')
        for ch in wtext:
            g = G[ch]
            pid = f"p{uid}_{len(glyph_uses)}"
            defs.append(f'<path id="{pid}" d="{g["d"]}"/>')
            glyph_uses.append((f'<use href="#{pid}" x="{x:.0f}"/>', gid))
            x += g["adv"] + track
    x -= track
    text_w = x
    paths = "".join(p for p, _ in glyph_uses)
    L = []
    if shadow:
        L.append(f'<g transform="translate(0,{shadow})" fill="#0b1f3a" stroke="#0b1f3a" stroke-width="{white_w}" stroke-linejoin="round" opacity=".22">{paths}</g>')
    L.append(f'<g fill="#fff" stroke="#fff" stroke-width="{white_w}" stroke-linejoin="round">{paths}</g>')
    L.append(f'<g fill="{INK}" stroke="{INK}" stroke-width="{ink_w}" stroke-linejoin="round">{paths}</g>')
    L.append("".join(p.replace("<use ", f'<use fill="url(#{gid})" ') for p, gid in glyph_uses))
    # 위쪽 살짝 밝은 광택 (흰 글자는 거의 안 보이고 노랑·분홍에만 은은히)
    end = text_w
    if with_paw:
        defs.append(f'<radialGradient id="pw{uid}" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#ffc9cd"/><stop offset="1" stop-color="#f08f9b"/></radialGradient>')
        size = 880
        px = text_w + 150 + size * 0.42
        L.append(paw(px, (top + bottom) / 2 - 20, size, uid))
        end = px + size * 0.55
    pad = white_w / 2 + 20
    vb_x, vb_y = -pad, top - pad
    vb_w, vb_h = end + pad * 2, (bottom - top) + pad * 2 + shadow
    lab = label or " ".join(w for w, _ in words)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb_x:.0f} {vb_y:.0f} {vb_w:.0f} {vb_h:.0f}" role="img" aria-label="{lab}">'
            f'<defs>{"".join(defs)}</defs>{"".join(L)}</svg>')
