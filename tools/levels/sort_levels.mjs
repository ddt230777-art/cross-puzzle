// 구슬 색 정리 단계 만들기·검증
//   node tools/levels/sort_levels.mjs make    → 단계 후보를 만들고 고름 (표준출력에 LEVELS 줄)
//   node tools/levels/sort_levels.mjs check   → src/game.html 에 들어 있는 단계를 다시 풀어서 최소 이동 수·해법을 확인
// 규칙: 통마다 4개까지. 맨 위 구슬(같은 색으로 이어진 묶음은 함께)을 같은 색 위나 빈 통으로 옮김. 자리가 모자라면 들어가는 만큼만.
import fs from "node:fs";
import path from "node:path";
const CAP = 4;
const topRun = t => { let i = t.length - 1; while (i > 0 && t[i - 1] === t[i]) i--; return t.length - i; };
export const canMove = (T, a, b) => a !== b && T[a].length > 0 && T[b].length < CAP && !doneTube(T[a]) && (!T[b].length || T[b].at(-1) === T[a].at(-1));
const doneTube = t => t.length === CAP && topRun(t) === CAP;
export function move(T, a, b) { const k = Math.min(topRun(T[a]), CAP - T[b].length), N = T.slice(); N[a] = T[a].slice(0, T[a].length - k); N[b] = T[b] + T[a].at(-1).repeat(k); return N; }
export const solved = T => T.every(t => !t.length || doneTube(t));
// 하한: 색 묶음 수 − 색 수 (한 번에 최대 1묶음 줄어듦) + 어느 통 바닥에도 없는 색 수 (빈 통으로 한 번은 가야 하고, 그때 묶음은 안 줄어듦)
function lower(T) {
  let blocks = 0; const col = new Set(), bot = new Set();
  for (const t of T) { for (let i = 0; i < t.length; i++) { col.add(t[i]); if (!i || t[i] !== t[i - 1]) blocks++; } if (t.length) bot.add(t[0]); }
  return blocks - col.size + (col.size - bot.size);
}
const key = T => T.slice().sort().join("|");
// A*: 하한이 정확(admissible)하고 일관적이므로 처음 꺼낸 완성 상태가 최소 이동
export function solve(T0, limit = 3e6, useH = true) {
  const h = useH ? lower : () => 0, g = new Map([[key(T0), 0]]), Q = []; let n = 0;
  const push = (f, x) => (Q[f] ||= []).push(x); push(h(T0), { T: T0, d: 0, p: null, m: null });
  for (let f = 0; f < Q.length; f++) while (Q[f] && Q[f].length) {
    const x = Q[f].pop(); if (g.get(key(x.T)) < x.d) continue;
    if (solved(x.T)) { const o = []; for (let y = x; y.p; y = y.p) o.push(y.m); return { min: x.d, sol: o.reverse(), n }; }
    if (++n > limit) return null;
    let seenEmpty = false; const T = x.T;
    for (let a = 0; a < T.length; a++) { seenEmpty = false; for (let b = 0; b < T.length; b++) {
      if (!canMove(T, a, b)) continue;
      if (!T[b].length) { if (seenEmpty || topRun(T[a]) === T[a].length) continue; seenEmpty = true; } // 빈 통끼리는 같음, 한 색뿐인 통을 빈 통으로 옮기는 건 헛수
      const N = move(T, a, b), k = key(N), d = x.d + 1; if ((g.get(k) ?? 1e9) <= d) continue;
      g.set(k, d); push(d + h(N), { T: N, d, p: x, m: [a, b] }); } }
  }
  return null;
}
export function rng(s) { return () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
// 아무 생각 없이 둘 때 풀리는 비율 (낮을수록 어려움)
export function luck(T0, rnd, runs = 400) { let w = 0; for (let r = 0; r < runs; r++) { let T = T0; for (let s = 0; s < 200; s++) {
  const M = []; for (let a = 0; a < T.length; a++) for (let b = 0; b < T.length; b++) if (canMove(T, a, b) && !(!T[b].length && topRun(T[a]) === T[a].length)) M.push([a, b]);
  const Z = M.filter(([a, b]) => T[b].length), P = Z.length ? Z : M; // 같은 색 위로 갈 수 있으면 그쪽 먼저
  if (!P.length) break; const [a, b] = P[Math.floor(rnd() * P.length)]; T = move(T, a, b); if (solved(T)) { w++; break; } } } return w / runs; }
function deal(C, E, rnd) { const a = []; for (let c = 0; c < C; c++) for (let i = 0; i < CAP; i++) a.push("abcdefghi"[c]);
  for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
  const T = []; for (let c = 0; c < C; c++) T.push(a.slice(c * CAP, c * CAP + CAP).join("")); for (let e = 0; e < E; e++) T.push(""); return T; }
// 단계 계획: [색 수, 빈 통 수, 원하는 최소 이동 수, 원하는 운 비율 범위(낮음, 높음)]. 1단계는 손가락 안내용으로 직접 정함
const PLAN = [[2,1,3],[3,2,7,.7,1],[3,2,10,.7,1],[4,2,12,.6,.95],[4,2,14,.35,.6],[5,2,16,.4,.7],[5,2,17,.2,.35],[6,2,19,.25,.45],[6,2,20,.1,.2],[7,2,22,.12,.25],[7,2,23,.05,.1],[8,2,25,.04,.1],[8,2,27,.015,.04],[9,2,29,.015,.04],[9,2,31,.001,.012]];
const b36 = m => m.map(([a, b]) => a.toString(36) + b.toString(36)).join("");
if (process.argv[2] === "make") {
  PLAN.forEach(([C, E, want, lo, hi], i) => { let best = null;
    if (!i) { const T = ["aabb", "bbaa", ""]; best = { ...solve(T), T, L: luck(T, rng(1)) }; }
    for (let s = 1; s < 4000 && !(best && best.min === want); s++) { const T = deal(C, E, rng(s * 7919 + i * 104729)); if (T.some(t => t && topRun(t) >= 3)) continue;
      const L = luck(T, rng(s), 400); if (L < lo || L > hi) continue; const r = solve(T); if (!r) continue;
      if (!best || Math.abs(r.min - want) < Math.abs(best.min - want)) best = { ...r, T, L }; }
    if (!best) throw new Error("단계 " + (i + 1) + " 후보 없음");
    console.log(`  ["${best.T.slice(0, C).join("|")}",${E},"${b36(best.sol)}"], // ${i + 1}: ${C}색 최소 ${best.min} 운 ${best.L.toFixed(3)} 탐색 ${best.n}`); });
}
if (process.argv[2] === "check") {
  const src = fs.readFileSync(path.join(path.dirname(new URL(import.meta.url).pathname), "../../src/game.html"), "utf8");
  const MLV = new Function("return " + src.match(/const MLV=(\[[\s\S]*?\n\]);/)[1])(); let bad = 0;
  MLV.forEach(([s, E, sol], i) => { const T0 = [...s.split("|"), ...Array(E).fill("")], C = s.split("|").length, cnt = {};
    for (const c of s.replace(/\|/g, "")) cnt[c] = (cnt[c] || 0) + 1;
    const shape = Object.keys(cnt).length === C && Object.values(cnt).every(v => v === CAP) && !T0.some(t => t && doneTube(t));
    let T = T0, legal = true; for (let j = 0; j < sol.length; j += 2) { const a = parseInt(sol[j], 36), b = parseInt(sol[j + 1], 36); if (!canMove(T, a, b)) { legal = false; break; } T = move(T, a, b); }
    const n = sol.length / 2, r = solve(T0), r0 = C <= 5 ? solve(T0, 3e6, false) : null, ok = shape && legal && solved(T) && r && r.min === n && (!r0 || r0.min === n); if (!ok) bad++;
    console.log(`${ok ? "OK " : "NG "} ${i + 1}단계 ${C}색 빈통${E} 최소 ${n} (A* ${r && r.min}${r0 ? ", 전체탐색 " + r0.min : ""}) 운 ${luck(T0, rng(99), 2000).toFixed(3)}`); });
  console.log(bad ? `문제 ${bad}개` : `모두 통과 (${MLV.length}단계)`); process.exit(bad ? 1 : 0);
}
