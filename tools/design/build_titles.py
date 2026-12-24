"""게임 제목 SVG 만들기 (시안 방식): 머리글용(발바닥 포함) head-*.svg, 메인 카드용 title-*.svg
단어 색 규칙: 첫 단어 흰색 → 둘째 노랑 → 셋째 분홍 (게임이 늘어나도 같은 규칙)"""
import json, sys
sys.path.insert(0, '/home/claude/design')
from title import title_svg
F = json.load(open('/home/claude/design/jua.json'))
OUT = '/home/claude/stone-game/assets'
ORDER = ["white", "yellow", "pink"]
GAMES = {"stone": "흑백 교대 퍼즐", "hanoi": "하노이의 탑", "tri": "삼각형 뒤집기", "frog": "개구리 뛰어넘기", "lamp": "등불 켜기", "sort": "구슬 색 정리"}
for k, name in GAMES.items():
    words = [(w, ORDER[i % 3]) for i, w in enumerate(name.split(" "))]
    open(f'{OUT}/head-{k}.svg', 'w').write(title_svg(F, words, with_paw=True))
    open(f'{OUT}/title-{k}.svg', 'w').write(title_svg(F, words, with_paw=False))
print("ok")
