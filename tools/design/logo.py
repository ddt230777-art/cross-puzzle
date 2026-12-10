"""게임 로고·제목 SVG: 아웃라인 글자에 '그림자 → 진한 테두리 → 흰 테두리 → 입체 채움(위 밝게·아래 어둡게) → 광택' 층을 쌓는 캐주얼 게임 로고 방식"""
import itertools
_uid = itertools.count()

def lighten(h, t):
    h = h.lstrip('#'); r, g, b = (int(h[i:i+2], 16) for i in (0, 2, 4))
    return '#%02x%02x%02x' % tuple(int(c + (255 - c) * t) if t > 0 else int(c * (1 + t)) for c in (r, g, b))

def logo_svg(font, text, colors, *, rot=None, dy=None, scale=None, outer="#1d3557", outer_w=150, white_w=60, shadow=72,
             track=-30, bevel=30, cls="", label=None, bob=False, shine=True):
    G = font["glyphs"]; n = len(text)
    rot = rot or [0]*n; dy = dy or [0]*n; scale = scale or [1]*n
    uid = next(_uid); defs, body = [], []
    top, bottom = -900, 160
    x = 0; ci = -1
    for i, ch in enumerate(text):
        g = G[ch]; adv = g["adv"]
        if ch == " ":
            x += adv; continue
        ci += 1
        base = colors[ci % len(colors)]
        c_top, c_mid, c_bot, c_edge = lighten(base, .55), base, lighten(base, -.12), lighten(base, -.38)
        gid, fid, cid = f"g{uid}_{i}", f"f{uid}_{i}", f"c{uid}_{i}"
        defs.append(f'<path id="{gid}" d="{g["d"]}"/>')
        defs.append(f'<linearGradient id="{fid}" x1="0" y1="{top+60}" x2="0" y2="{bottom}" gradientUnits="userSpaceOnUse">'
                    f'<stop offset="0" stop-color="{c_top}"/><stop offset=".45" stop-color="{c_mid}"/><stop offset="1" stop-color="{c_bot}"/></linearGradient>')
        defs.append(f'<clipPath id="{cid}"><use href="#{gid}"/></clipPath>')
        cx = adv / 2
        tr = f'translate({x + cx:.0f},{dy[i]}) rotate({rot[i]}) scale({scale[i]}) translate({-cx:.0f},0)'
        L = []
        if shadow:
            L.append(f'<use href="#{gid}" transform="translate(0,{shadow})" fill="#0b1f3a" stroke="#0b1f3a" stroke-width="{outer_w}" stroke-linejoin="round" opacity=".28"/>')
        L.append(f'<use href="#{gid}" fill="{outer}" stroke="{outer}" stroke-width="{outer_w}" stroke-linejoin="round"/>')
        if white_w:
            L.append(f'<use href="#{gid}" fill="#fff" stroke="#fff" stroke-width="{white_w}" stroke-linejoin="round"/>')
        # 입체 채움: 아래 가장자리 어둡게(c_edge), 위 가장자리 밝게(흰빛), 가운데 그라데이션
        L.append(f'<g clip-path="url(#{cid})"><use href="#{gid}" fill="{c_edge}"/>'
                 f'<use href="#{gid}" transform="translate(0,{-bevel})" fill="{lighten(base,.8)}"/>'
                 f'<use href="#{gid}" transform="translate(0,{bevel*0.6:.0f})" fill="url(#{fid})"/>'
                 + (f'<ellipse cx="{adv*0.3:.0f}" cy="{top+230}" rx="{adv*0.16:.0f}" ry="58" fill="#fff" opacity=".75" transform="rotate(-18 {adv*0.3:.0f} {top+230})"/>' if shine else '')
                 + '</g>')
        anim = f' class="bob" style="animation-delay:{i*0.14:.2f}s"' if bob else ""
        body.append(f'<g transform="{tr}"><g{anim}>{"".join(L)}</g></g>')
        x += adv + track
    pad = outer_w
    w = x - track + pad * 2
    y0 = top - pad - 40 + min(dy); h = (bottom - top) + pad * 2 + shadow + 40 + (max(dy) - min(dy))
    lab = label or text
    return (f'<svg class="{cls}" viewBox="{-pad} {y0} {w:.0f} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{lab}">'
            f'<defs>{"".join(defs)}</defs>{"".join(body)}</svg>')
