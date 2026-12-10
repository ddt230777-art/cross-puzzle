(() => {
  const D = window.F3dbg, el = document.getElementById('f');
  F3.mount(el);
  F3.sync(['W','.','B'], 1, [], null, true);
  setTimeout(() => {
    const T = D.THREE, mid = D.posOf(1, 0), c = D.c;
    // 그림용: 두 개구리와 연잎을 가운데 쪽으로 당겨서 크게 보이게
    [0, 2].forEach(i => {
      const q = D.posOf(i, 0).lerp(mid, 0.16), pad = D.pads[i], f = D.frogAt[i];
      if (pad) { window.gsap.killTweensOf(pad.position); pad.position.set(q.x, 0, q.z); }
      f.position.set(q.x, 0.04, q.z);
    });
    c.fov = 30; c.position.set(mid.x, 4.9, mid.z + 8.6); c.lookAt(mid.x, 0.6, mid.z - 0.55); c.updateProjectionMatrix();
    D.frogAt.forEach((f, i) => {
      if (!f) return; const u = f.userData;
      (u.idle || []).forEach(t => t.kill()); u.eyes.forEach(e => e.scale.y = 1);
      const toward = i === 0 ? 0.6 : -0.6;
      f.rotation.y = Math.atan2(c.position.x - f.position.x, c.position.z - f.position.z) + toward;
    });
  }, 1200);
})();
