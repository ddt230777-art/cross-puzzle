// 멍멍이·부엉이·펭귄 돌 다시 디자인 (2026-12-17): 더 둥근 찹쌀떡 돌 + 크고 낮게 놓인 눈 + 작은 이목구비
function stoneChar2(kind,v,i){
  const B=v==="B",top=`url(#nk${v})`,side=`url(#nkSide${v})`,ol=B?"#000":"#aab1bf",d=-(((i||0)*.61)%2.6).toFixed(2),blinkD=(d*1.7).toFixed(2);
  const ex=((i||0)*5+(B?3:0))%6,ey=kind==="owl"?61:64,L=kind==="owl"?37:37.5,R=100-L;
  const ink="#262a3a";
  // 눈 바탕이 어두우면(흑 강아지) 눈 둘레에 옅은 테를 둘러 보이게 함
  const ring=false;
  const op=x=>kind==="owl"
    ?`<circle cx="${x}" cy="${ey}" r="8.4" fill="url(#ow${v})" stroke="${B?"#1b1d2b":"#c98a18"}" stroke-width=".9"/><circle cx="${x+.3}" cy="${ey+.5}" r="5" fill="#1b1d2b"/><circle cx="${x+2.2}" cy="${ey-2}" r="2.1" fill="#fff"/><circle cx="${x-1.6}" cy="${ey+2.5}" r="1" fill="#fff"/>`
    :B&&kind==="dog"?`<ellipse cx="${x}" cy="${ey}" rx="5.4" ry="6.4" fill="#f3f5fa"/><circle cx="${x+.6}" cy="${ey+1}" r="3.9" fill="#11121b"/><circle cx="${x+1.9}" cy="${ey-1.2}" r="1.5" fill="#fff"/><circle cx="${x-.6}" cy="${ey+2.6}" r=".7" fill="#fff"/>`:`<ellipse cx="${x}" cy="${ey}" rx="5.2" ry="6.2" fill="#161822"/><circle cx="${x+1.7}" cy="${ey-2.3}" r="2.1" fill="#fff"/><circle cx="${x-1.6}" cy="${ey+2.4}" r="1" fill="#fff" opacity=".9"/>`;
  const lc=B&&kind!=="peng"?"#e9ecf5":ink, lco=kind==="owl"?(B?"#ffd66b":"#8a6300"):lc;
  const happy=x=>`<path d="M${x-5} ${ey+1.2} Q${x} ${ey-5} ${x+5} ${ey+1.2}" stroke="${lco}" stroke-width="2.5" fill="none" stroke-linecap="round"/>`;
  const sleepy=x=>`<path d="M${x-5} ${ey-.4} Q${x} ${ey+4.2} ${x+5} ${ey-.4}" stroke="${lco}" stroke-width="2.3" fill="none" stroke-linecap="round"/>`;
  const eyeG=s=>`<g class="eyes" style="animation-delay:${blinkD}s">${s}</g>`;
  const EYES=[eyeG(op(L)+op(R)),happy(L)+happy(R),sleepy(L)+sleepy(R),eyeG(op(L))+happy(R),eyeG(op(L)+op(R)),happy(L)+happy(R)][ex];
  const blush=(o=.6,y=ey+7.5,dx=24.5)=>`<ellipse cx="${50-dx}" cy="${y}" rx="6.2" ry="3.6" fill="url(#blush)" opacity="${o}"/><ellipse cx="${50+dx}" cy="${y}" rx="6.2" ry="3.6" fill="url(#blush)" opacity="${o}"/>`;
  let back="",under="",deco="",mouth="",front="";
  if(kind==="dog"){
    // 강아지: 머리 위쪽 양옆에서 아래로 늘어진 작은 귀 + 눈썹 점 + 작은 주둥이·코 + ω 입
    const ear=B?"#c88c55":"#e3a96d",earD=B?"#8a5a2e":"#b97d45",earIn=B?"#a8703f":"#cf935a",tan=B?"#d9a066":"#f0c99a";
    front=`<g class="ear-l"><path d="M31 41 C22 37 13 42 13 51 C13 59 17 64 21 63 C25 62 26 56 29 52 C32 48 35 44 31 41Z" fill="${ear}" stroke="${earD}" stroke-width="1.3"/><path d="M27 45 C21 44 17 49 17.5 55 C18 59 20 59.5 21.5 57Z" fill="${earIn}" opacity=".5"/></g>
      <g class="ear-r"><path d="M69 41 C78 37 87 42 87 51 C87 59 83 64 79 63 C75 62 74 56 71 52 C68 48 65 44 69 41Z" fill="${ear}" stroke="${earD}" stroke-width="1.3"/><path d="M73 45 C79 44 83 49 82.5 55 C82 59 80 59.5 78.5 57Z" fill="${earIn}" opacity=".5"/></g>`;
    under=(B?`<ellipse cx="${L}" cy="${ey-9.5}" rx="3.2" ry="2.2" fill="${tan}"/><ellipse cx="${R}" cy="${ey-9.5}" rx="3.2" ry="2.2" fill="${tan}"/>`
      :`<ellipse cx="${R+.5}" cy="${ey-1}" rx="9.5" ry="9" fill="#f0d2ad" opacity=".85"/>`)
      +`<ellipse cx="50" cy="${ey+9}" rx="10" ry="7" fill="${B?"#d9a066":"#fbf3e8"}"/>`+blush(B?.45:.7,ey+6.5,26);
    const tongue=(ex===1||ex===5)?`<path class="tongue" d="M47.6 ${ey+12.6} q2.4 6.2 4.8 0Z" fill="#f2768e"/>`:"";
    mouth=`<path d="M46.6 ${ey+5.6} Q50 ${ey+4.4} 53.4 ${ey+5.6} Q53 ${ey+8.6} 50 ${ey+9} Q47 ${ey+8.6} 46.6 ${ey+5.6}Z" fill="#1b1d29"/><ellipse cx="48.8" cy="${ey+5.9}" rx="1.3" ry=".7" fill="#fff" opacity=".75"/>
      <path d="M45.4 ${ey+11.4} Q47.7 ${ey+13.8} 50 ${ey+11.4} Q52.3 ${ey+13.8} 54.6 ${ey+11.4}" stroke="#1b1d29" stroke-width="1.6" fill="none" stroke-linecap="round"/>`+tongue}
  if(kind==="owl"){
    // 부엉이: 동글동글한 깃털 뭉치 귀 + 하트 모양 얼굴판 + 큰 눈 + 작은 부리 + 배 깃털
    const disc=B?"#5b5f80":"#ffffff",discE=B?"#7a7fa3":"#e2e7f0",tuft=top;
    back=`<g class="ear-l"><path d="M24 47 C19 42 18 35 22 31 C24 35 27 35 29 34 C29 38 31 40 34 41 C33 44 30 46 24 47Z" fill="${tuft}" stroke="${ol}" stroke-width="1.4" stroke-linejoin="round"/></g>
      <g class="ear-r"><path d="M76 47 C81 42 82 35 78 31 C76 35 73 35 71 34 C71 38 69 40 66 41 C67 44 70 46 76 47Z" fill="${tuft}" stroke="${ol}" stroke-width="1.4" stroke-linejoin="round"/></g>`;
    under=`<path d="M50 53 C46 46 26 45 24 59 C23 70 34 75 42 73 C46 72 49 70 50 70 C51 70 54 72 58 73 C66 75 77 70 76 59 C74 45 54 46 50 53Z" fill="${disc}" stroke="${discE}" stroke-width="1.6"/>
      <path d="M40 79.5 q2.4 2.4 4.8 0 M47.6 82.5 q2.4 2.4 4.8 0 M55.2 79.5 q2.4 2.4 4.8 0" stroke="${B?"#5d6283":"#c6cedc"}" stroke-width="1.5" fill="none" stroke-linecap="round"/>`;
    deco=blush(B?.4:.6,ey+8.5,23);
    mouth=`<path d="M47 ${ey+4} Q50 ${ey+2.6} 53 ${ey+4} L50 ${ey+9.2}Z" fill="#f4a338" stroke="#c97818" stroke-width=".8" stroke-linejoin="round"/>`}
  if(kind==="peng"){
    // 펭귄: 3D 펭귄처럼 눈을 감싸는 흰 두 덩이 얼굴 + 작은 날개 + 노란 발. 흑 = 남색 펭귄, 백 = 하늘빛 모자의 흰 펭귄
    const mask=B?"#f8f7f3":"#ffffff",hood=B?null:"#c3d3e6",hoodE="#9fb3cc";
    const face=`M50 63 C48 55 42 50 35 51 C25 52 22 62 25 70 C28 78 38 83 50 83 C62 83 72 78 75 70 C78 62 75 52 65 51 C58 50 52 55 50 63Z`;
    back=`<g class="wing-l"><path d="M12 62 C3 66 3 78 9 83 C12 78 14 71 15 64Z" fill="${B?top:hood}" stroke="${B?ol:hoodE}" stroke-width="1.4"/></g>
      <g class="wing-r"><path d="M88 62 C97 66 97 78 91 83 C88 78 86 71 85 64Z" fill="${B?top:hood}" stroke="${B?ol:hoodE}" stroke-width="1.4"/></g>`;
    under=(B?"":`<path d="M10 64 C10 47 28 38 50 38 C72 38 90 47 90 64 C86 58 80 54 72 52 C62 49.5 54 54 50 61 C46 54 38 49.5 28 52 C20 54 14 58 10 64Z" fill="${hood}" opacity=".95"/>`)
      +(B?`<path d="${face}" fill="${mask}"/>`:"")+blush(.65,ey+7.5,24);
    front=`<ellipse cx="41" cy="88.5" rx="6" ry="3" fill="#ffb02e" stroke="#d88a12" stroke-width="1"/><ellipse cx="59" cy="88.5" rx="6" ry="3" fill="#ffb02e" stroke="#d88a12" stroke-width="1"/>`;
    mouth=`<path d="M46.4 ${ey+4.4} Q50 ${ey+2.8} 53.6 ${ey+4.4} Q52 ${ey+8.6} 50 ${ey+9} Q48 ${ey+8.6} 46.4 ${ey+4.4}Z" fill="#ffa62b" stroke="#c97d0f" stroke-width=".8"/>`}
  const g=`${back}<ellipse cx="50" cy="73" rx="41" ry="17" fill="${side}" stroke="${ol}" stroke-width="1.6"/><ellipse cx="50" cy="63" rx="41" ry="25" fill="${top}" stroke="${ol}" stroke-width="1.4"/>
    <path d="M11 68 Q50 96 89 68" stroke="url(#nkRim)" stroke-width="2" fill="none" opacity="${B?.55:.35}"/>
    <ellipse cx="32" cy="48" rx="12" ry="5" fill="#fff" opacity="${B?.28:.75}" transform="rotate(-18 32 48)"/><ellipse cx="44.5" cy="42.5" rx="3" ry="1.6" fill="#fff" opacity="${B?.4:.9}"/>
    ${under}${EYES}${deco}${mouth}${front}`;
  return `<svg class="sl ch2 stonec ${kind}" viewBox="0 0 100 100" aria-hidden="true"><ellipse class="shd" cx="50" cy="89" rx="38" ry="6.5"/><g class="body" style="animation-delay:${d}s">${g}</g></svg>`}
