#!/bin/bash
# 펭귄 블록을 게임에 넣고 → 렌더 페이지 다시 만들고 → 비교 렌더
set -e
cd /home/claude/design/pengref
/usr/bin/python3 - <<'PY'
p='/home/claude/stone-game/index.html'; s=open(p).read()
a=s.index('// ===== 펭귄 말 (개구리 대신 고를 수 있음)'); b=s.index('function makeChar(v) {')
s=s[:a]+open('/home/claude/design/pengref/peng_block.js').read()+s[b:]; open(p,'w').write(s)
PY
cd /home/claude/design && /usr/bin/python3 regen_render.py >/dev/null
cd /home/claude/design/pengref && ELEV=${ELEV:-4} timeout 200 /usr/bin/python3 studio.py $1 > /tmp/studio_$1.log 2>&1; head -1 /tmp/studio_$1.log
/usr/bin/python3 facecmp.py $1 >/dev/null
