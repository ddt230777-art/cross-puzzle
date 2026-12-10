(() => {
  const KIND = window.__KIND || 'peng';
  const D = window.F3dbg, el = document.getElementById('f');
  F3.mount(el); F3.setChar(KIND);
  F3.sync(['W','.','B'], 1, [], null, true);
  setTimeout(() => {
    const mid = D.posOf(1, 0), c = D.c;
    [0, 2].forEach(i => { const q = D.posOf(i, 0).lerp(mid, 0.2), pad = D.pads[i], f = D.frogAt[i];
      if (pad) { window.gsap.killTweensOf(pad.position); pad.position.set(q.x, 0, q.z); } f.position.set(q.x, 0.04, q.z); });
    c.fov = 28; c.position.set(mid.x, 4.0, mid.z + 9.4); c.lookAt(mid.x, 0.66, mid.z - 0.45); c.updateProjectionMatrix();
    D.frogAt.forEach((f, i) => { if (!f) return; const u = f.userData; (u.idle || []).forEach(t => t.kill()); u.eyes.forEach(e => e.scale.y = 1);
      if (u.pivot) u.pivot.rotation.z = 0;
      f.rotation.y = Math.atan2(c.position.x - f.position.x, c.position.z - f.position.z) + (i === 0 ? 0.42 : -0.42); });
  }, 1300);
})();
