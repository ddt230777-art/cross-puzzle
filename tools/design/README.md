# 메인 화면 그림 만들기

- `outline.py`: 글꼴(Bagel Fat One) 글자를 벡터 도형으로 바꿈 → 로고·제목이 어느 폰에서나 똑같이 보임
- `logo.py`: 아웃라인 글자에 그림자·진한 테두리·흰 테두리·입체 채움·광택 층을 쌓아 게임 로고 SVG를 만듦
- `build_home_assets.py`: 로고·리본 글자·게임 제목 SVG를 만듦 (`src/assets/title-*.svg`)
- `shoot.py` + `h_hero.js` / `f_hero.js`: 실제 게임 3D 모듈(하노이·개구리)로 카드 그림을 렌더링 (투명 배경 PNG)
- `shoot2d.py`: 흑백 교대 카드 그림 (게임 속 냥이돌 SVG 2×2)
- `shoot_tri.py`: 삼각형 뒤집기 카드 그림 (실제 게임 판을 찍음)

렌더링한 PNG는 288px WebP로 줄여 `src/assets/art-*.webp`에 넣음 (화면 96px의 3배).
