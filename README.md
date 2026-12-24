# 교차퍼즐 (테스트 버전)

흑백 교대 · 하노이의 탑 · 삼각형 뒤집기 · 개구리 뛰어넘기 · 등불 켜기 · 구슬 색 정리 퍼즐 모음.

## 친구에게 보내는 방법 (카톡)

이 저장소에 코드를 올리면 GitHub Actions가 자동으로 두 가지를 만들어요.

| 받는 사람 | 보낼 것 | 설치 방법 |
|---|---|---|
| 안드로이드 | APK 링크 `https://github.com/<계정>/<저장소>/releases/download/test-build/cross-puzzle.apk` | 링크 열기 → 다운로드 → 설치 (처음 한 번 '출처를 알 수 없는 앱' 허용) |
| 아이폰·안드로이드 모두 | 웹앱 링크 `https://<계정>.github.io/<저장소>/` | 링크 열기 → 바로 플레이. 앱처럼 쓰려면 사파리/크롬에서 '홈 화면에 추가' |

- 카톡 안에서 링크를 누르면 카톡 내장 브라우저로 열려요. 게임은 그대로 할 수 있고, 홈 화면에 추가하려면 오른쪽 아래(또는 위) 메뉴에서 '다른 브라우저로 열기'를 누르세요.
- APK 파일 자체를 카톡으로 보내는 것보다 링크로 보내는 게 안전하고 간단해요.
- 진행 상황(코인·별)은 각자 폰에 저장돼요.
- 광고는 테스트용 5초 체험 광고예요. 실제 광고(AdMob)는 아직 붙이지 않았어요.

## 처음 한 번만 할 일

1. 저장소 **Settings → Pages → Build and deployment → Source** 를 **GitHub Actions** 로 바꾸기
2. **Actions** 탭에서 두 작업(안드로이드 테스트 APK, 웹앱 배포)이 초록색으로 끝나는지 확인

## 폴더

- `src/game.html` — 게임 원본 (한 파일)
- `scripts/build-web.mjs` — 원본 → `www/` (라이브러리·글꼴을 앱 안에 넣고, 오프라인 실행용 서비스워커 추가)
- `tools/levels/sort_levels.mjs` — 구슬 색 정리 단계 만들기(`make`)·전 단계 풀이 검증(`check`)
- `android/` — Capacitor 안드로이드 프로젝트 (세로 고정, 아이콘·스플래시 포함)
- `resources/` — 아이콘·스플래시 원본

## 직접 빌드 (Android Studio가 있을 때)

```bash
npm ci
npm run sync          # www 만들기 + 안드로이드로 복사
cd android && ./gradlew assembleDebug
```

`android/app/test-signing.keystore` 는 테스트 배포 전용 서명 키예요(비밀번호 android). 매번 같은 키로 서명해야 친구 폰에서 업데이트 설치가 돼요. 플레이 스토어에 낼 때는 따로 만든 비공개 키로 바꾸세요.
