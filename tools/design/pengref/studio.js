// 참고 이미지와 비교용 스튜디오 렌더: 게임과 같은 조명·톤매핑으로 펭귄 한 마리씩 정면 렌더 + 부위 ID 렌더
window.__studio = async (opts) => {
  const D = window.F3dbg, T = D.THREE, el = document.getElementById('f');
  if (!window.__mounted) { F3.mount(el); F3.setChar('peng'); F3.sync(['W', '.', 'B'], 1, [], null, true); await new Promise(r => setTimeout(r, 700)); window.__mounted = 1; }
  const r = D.r; r.setAnimationLoop(null); r.setPixelRatio(1); r.setSize(opts.w, opts.h, false);
  const sc = new T.Scene(); sc.environment = D.s.environment; sc.environmentIntensity = D.s.environmentIntensity;
  const key = new T.DirectionalLight("#fff4e0", 2.7); key.position.set(-5, 11, 6); key.castShadow = true; key.shadow.mapSize.set(2048, 2048);
  Object.assign(key.shadow.camera, { left: -3, right: 3, top: 3, bottom: -3 }); key.shadow.radius = 4; key.shadow.bias = -.0005; sc.add(key);
  sc.add(new T.HemisphereLight("#e8fbff", "#c9e6a5", .65));
  const ground = new T.Mesh(new T.PlaneGeometry(30, 30), new T.ShadowMaterial({ opacity: .14 })); ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; sc.add(ground);
  const p = D.makePenguin(opts.v), u = p.userData;
  (u.idle || []).forEach(t => t && t.kill && t.kill()); u.idle = [];
  window.gsap.killTweensOf([u.sq.scale, u.bob.scale, u.bob.position, u.pivot.rotation, ...u.eyes.map(e => e.scale), ...u.flippers.map(f => f.rotation)]);
  u.sq.scale.set(1, 1, 1); u.bob.scale.set(1, 1, 1); u.bob.position.set(0, 0, 0); u.pivot.rotation.set(0, 0, 0); u.eyes.forEach(e => e.scale.set(1, 1, 1));
  u.flippers.forEach(f => f.rotation.set(0, 0, f.userData.s * .26));
  p.position.set(0, 0, 0); p.rotation.set(0, opts.yaw || 0, 0); sc.add(p);
  const Hb = 1.02 * p.scale.x, cam = new T.PerspectiveCamera(opts.fov || 20, opts.w / opts.h, .05, 100), el2 = (opts.elev || 10) * Math.PI / 180, dist = (opts.dist || 3.6) * Hb;
  const tgt = new T.Vector3(0, Hb * (opts.lookY || .52), 0); cam.position.set(0, tgt.y + dist * Math.sin(el2), dist * Math.cos(el2)); cam.lookAt(tgt); cam.updateProjectionMatrix();
  r.setClearColor(0x000000, 0); r.render(sc, cam); const normal = r.domElement.toDataURL('image/png');
  // ID 렌더: 부위마다 단색
  const C = c => new T.Color(c).getHex(), ids = [], keep = new Map();
  const idTex = new T.CanvasTexture(D.paintPenguin({ body: [255, 0, 0], belly: [0, 255, 0], cheek: [0, 0, 255], ca: 1 })); idTex.colorSpace = T.SRGBColorSpace;
  const tbl = [[C(D.PCOL.eye), '#ff00ff'], [C('#ffffff'), '#ffffff'], [C(D.PCOL.beak), '#ff8000'], [C(D.PCOL.yel), '#ffff00'], [C(D.PCOL.red), '#00ffff'], [C(D.PCOL.bow), '#8000ff'], [C(D.PTEAM[opts.v].body), '#800000']];
  p.traverse(o => { if (!o.isMesh) return; keep.set(o, o.material); let m;
    if (o.material.map) m = new T.MeshBasicMaterial({ map: idTex, toneMapped: false });
    else { const hit = tbl.find(([h]) => h === o.material.color.getHex()); m = new T.MeshBasicMaterial({ color: hit ? hit[1] : '#808080', toneMapped: false }); }
    o.material = m; });
  ground.visible = false; r.setClearColor(0x000000, 0); r.render(sc, cam); const id = r.domElement.toDataURL('image/png');
  keep.forEach((m, o) => o.material = m); sc.remove(p);
  return { normal, id };
};
