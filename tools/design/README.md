# 메인 화면 그림 만들기

- `outline.py`: 글꼴(Bagel Fat One) 글자를 벡터 도형으로 바꿈 → 로고·제목이 어느 폰에서나 똑같이 보임
- `logo.py`: 아웃라인 글자에 그림자·진한 테두리·흰 테두리·입체 채움·광택 층을 쌓아 게임 로고 SVG를 만듦
- `build_home_assets.py`: 메인 로고 SVG를 만듦 (Bagel Fat One)
- `title.py` + `build_titles.py`: 게임 제목 SVG (사용자 시안 방식 스티커 글자, Jua). 머리글용 `head-*.svg`(발바닥 포함), 카드용 `title-*.svg`. 단어 색 규칙: 흰색 → 노랑 → 분홍
- `shoot.py` + `h_hero.js` / `f_hero.js`: 실제 게임 3D 모듈(하노이·개구리)로 카드 그림을 렌더링 (투명 배경 PNG)
- `shoot2d.py`: 흑백 교대 카드 그림 (게임 속 냥이돌 SVG 2×2)
- `shoot_tri.py`: 삼각형 뒤집기 카드 그림 (실제 게임 판을 찍음)

렌더링한 PNG는 288px WebP로 줄여 `src/assets/art-*.webp`에 넣음 (화면 96px의 3배).
- `c_hero.js`: 캐릭터 고르기 창의 미리보기 그림 (펭귄·개구리, `src/assets/char-*.webp`)
- `regen_render.py`: 게임의 3D 모듈로 렌더링용 페이지 다시 만들기 (모델을 고친 뒤 먼저 실행)
- `anim_cap.py`: 펭귄 점프·뛰어넘기를 슬로모션으로 여러 장 찍어 동작 확인

## 펭귄을 참고 이미지와 맞추기 (`pengref/`)
참고 이미지(`ref.png`, 사용자가 준 장난감 펭귄 2마리 사진)는 저장소에 넣지 않음. `pengref/` 폴더에 넣고 실행.
- `studio.js` + `studio.py`: 게임과 같은 조명·톤매핑으로 펭귄을 정면(눈높이 카메라 4°)에서 렌더링 → 참고 이미지 자리에 맞춰 나란히(`_sbs`)·실루엣 겹쳐보기(`_overlay`) 그림, 부위 ID 렌더로 부위별 색 측정(`_colors.json`)
- `facecmp.py`: 흰 얼굴·배 테두리, 눈·부리 위치를 참고 이미지 위에 겹쳐 그림 (`_face`)
- `calib.py`: 부위별 중앙값 색(참고 vs 렌더)을 비교해 바탕색을 선형공간 비율로 고침 (`--apply`로 반영, 0.8배씩 천천히)
- `run.sh 이름`: 펭귄 코드를 게임에 넣고 → 렌더 페이지 다시 만들고 → 비교 그림까지 한 번에

## 동물 돌 스킨 미리보기 (`skins/`)
- `build.py`: 게임 파일의 `stoneChar` 그대로 뽑아 흑·백 × 표정 6종 + 실제 판 크기(44px) 시트를 만듦. `shot.py 출력.png 종류목록`으로 렌더링
- `new.js`·`extra_defs.svg`: 2026-12-17 멍멍이·부엉이·펭귄 새 디자인 원본 (게임에 반영됨)
