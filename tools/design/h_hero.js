(() => {
  const D = window.H3dbg, el = document.getElementById('h');
  H3.mount(el);
  H3.sync([[6,5,4,3],[1],[2]], 6, null, [false,false,false], true);
  setTimeout(() => {
    const dims = D.dims, r1 = D.rings.get(1);
    D.root.rotation.y = 0.5;
    // 맨 위 빨간 고리가 집혀서 A 기둥 위에 떠 있는 장면
    r1.position.set(D.PX[0], dims.hover - 0.15, 0); r1.rotation.set(0.28, 0, 0.12);
    const c = D.c; c.fov = 30; c.position.set(-0.9, 7.6, 12.4); c.lookAt(-1.25, 1.65, 0.4); c.updateProjectionMatrix();
  }, 900);
})();
