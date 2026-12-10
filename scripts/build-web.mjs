// src/game.html → www/ (앱·PWA용): CDN 라이브러리와 웹폰트를 로컬 파일로 바꾸고, 매니페스트·서비스워커를 붙임
import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";

const root = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");
const nm = (...p) => path.join(root, "node_modules", ...p);
const www = path.join(root, "www");
fs.rmSync(www, { recursive: true, force: true });
fs.mkdirSync(path.join(www, "lib/three/addons/environments"), { recursive: true });
fs.mkdirSync(path.join(www, "lib/three/addons/geometries"), { recursive: true });
fs.mkdirSync(path.join(www, "fonts/files"), { recursive: true });

// 라이브러리
const cp = (from, to) => fs.copyFileSync(from, path.join(www, to));
// src/lib: 아티팩트와 같은 라이브러리 (three는 esbuild로 줄인 것)
fs.cpSync(path.join(root, "src/lib"), path.join(www, "lib"), { recursive: true });
// 메인 화면 그림·제목 (실제 게임 3D로 렌더링한 카드 그림, 아웃라인 제목 SVG)
fs.cpSync(path.join(root, "src/assets"), path.join(www, "assets"), { recursive: true });

// 웹폰트 (woff2만, 한글은 글자 범위별로 나뉘어 있어 쓰는 글자만 받아짐)
let css = "";
const fontCss = (pkg, file) => {
  let c = fs.readFileSync(nm("@fontsource", pkg, file), "utf8");
  c = c.replace(/,\s*url\(\.\/files\/[^)]+\.woff\) format\('woff'\)/g, "");
  for (const m of c.matchAll(/url\(\.\/files\/([^)]+\.woff2)\)/g)) fs.copyFileSync(nm("@fontsource", pkg, "files", m[1]), path.join(www, "fonts/files", m[1]));
  css += c + "\n";
};
fontCss("jua", "400.css");
fontCss("black-han-sans", "400.css");
for (const w of [400, 500, 700]) fontCss("noto-sans-kr", `${w}.css`);
fs.writeFileSync(path.join(www, "fonts/fonts.css"), css);

// 아이콘·매니페스트
fs.cpSync(path.join(root, "resources/web"), www, { recursive: true });

// index.html
let h = fs.readFileSync(path.join(root, "src/game.html"), "utf8");
const must = (a, b) => { if (!h.includes(a)) throw new Error("not found: " + a.slice(0, 60)); h = h.replace(a, b); };
must('<link rel="preconnect" href="https://fonts.googleapis.com">\n', "");
h = h.replace(/<link [^>]*href="https:\/\/fonts\.googleapis\.com\/css2[^>]*>/, '<link rel="stylesheet" href="fonts/fonts.css">');
// 원본은 이미 ./lib/ 의 로컬 라이브러리를 씀 (아티팩트에도 같은 파일을 함께 올림)
for (const f of ["./lib/three/three.module.js", "./lib/three/addons/", "./lib/gsap.min.js"]) if (!h.includes(f)) throw new Error("not found: " + f);
if (/https?:\/\/(cdn|fonts)\./.test(h)) throw new Error("외부 주소가 남아 있음");
const head = `<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#8fd3ea">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="교차퍼즐">
<link rel="icon" href="icons/icon-192.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
`;
h = h.replace(/<\/title>/, "</title>\n" + head);
h = h.replace(/<\/body>|$/, `<script>if("serviceWorker"in navigator&&!window.Capacitor&&(location.protocol==="https:"||location.hostname==="localhost"))addEventListener("load",()=>navigator.serviceWorker.register("sw.js"));</script>\n</body>`);
fs.writeFileSync(path.join(www, "index.html"), h);

// 서비스워커: 핵심 파일은 미리 저장, 글꼴 조각은 처음 쓸 때 저장 → 한 번 열면 오프라인에서도 실행
const assets = fs.readdirSync(path.join(www, "assets")).map(f => "assets/" + f);
const core = [...assets, "./", "index.html", "manifest.webmanifest", "fonts/fonts.css", "lib/gsap.min.js", "lib/three/three.module.js", "lib/three/three.core.js",
  "lib/three/addons/environments/RoomEnvironment.js", "lib/three/addons/geometries/RoundedBoxGeometry.js", "icons/icon-192.png", "icons/icon-512.png"];
const ver = crypto.createHash("sha1").update(core.filter(f => f !== "./").map(f => fs.readFileSync(path.join(www, f))).join("")).digest("hex").slice(0, 10);
fs.writeFileSync(path.join(www, "sw.js"), `const V="cp-${ver}",CORE=${JSON.stringify(core)};
self.addEventListener("install",e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener("fetch",e=>{if(e.request.method!=="GET"||new URL(e.request.url).origin!==location.origin)return;
  e.respondWith(caches.match(e.request,{ignoreSearch:true}).then(r=>r||fetch(e.request).then(res=>{if(res.ok){const cl=res.clone();caches.open(V).then(c=>c.put(e.request,cl))}return res})))});
`);
console.log("www 빌드 완료, 버전", ver);
