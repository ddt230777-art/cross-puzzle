"""메인 화면 자산 만들기: 로고·리본(인라인 SVG 조각), 게임 제목 SVG 파일, 카드 그림 WebP"""
import json, sys
sys.path.insert(0, '/home/claude/design')
from logo import logo_svg
from PIL import Image
OUT = '/home/claude/stone-game/assets'
F = json.load(open('/home/claude/design/bagel.json'))

# 1) 로고 (홈 화면 가운데, 글자마다 통통 튀는 애니메이션)
logo = logo_svg(F, "교차퍼즐", ["#3d9bff", "#ff5aa0", "#ffbf1f", "#37c15c"], rot=[-6, 4, -3, 6], dy=[10, -45, 15, -30],
                outer_w=150, white_w=64, cls="logo-svg", bob=True)
# 2) 리본 위 글자: 흰 글자 + 진한 테두리
rib_text = logo_svg(F, "4가지 두뇌 퍼즐", ["#ffffff"], outer="#8c1d44", outer_w=90, white_w=0, shadow=0, bevel=12, track=-10, shine=False, cls="rib-t")
# 3) 게임 제목 (카드·게임 화면 머리글에 같이 씀)
T = {'stone': ("흑백 교대", ["#3b4160", "#dfe6f3", "#ff8a1f", "#ff8a1f"]),
     'hanoi': ("하노이의 탑", ["#ff4d5e", "#ff8a1f", "#f5b800", "#3cc35a", "#2f8cff"]),
     'tri':   ("삼각형 뒤집기", ["#d6336c", "#2f6bd8", "#e8a110", "#7b4fd6", "#e5602a", "#b8338f"]),
     'frog':  ("개구리 뛰어넘기", ["#3fb832", "#3fb832", "#3fb832", "#ff5f9c", "#ff5f9c", "#ff5f9c", "#ff5f9c"])}
for k, (t, c) in T.items():
    svg = logo_svg(F, t, c, outer="#22314f", outer_w=92, white_w=34, shadow=38, track=-18, bevel=16, shine=False)
    open(f'{OUT}/title-{k}.svg', 'w').write(svg)
json.dump({"logo": logo, "ribbon_text": rib_text}, open('/home/claude/design/home_snips.json', 'w'), ensure_ascii=False)

print('titles ok')
