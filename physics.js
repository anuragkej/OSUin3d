const radius = 0.31;

export function local(p, v) {
  const x = p.x - v.x,
    y = p.y - v.y,
    c = Math.cos(v.angle),
    s = Math.sin(v.angle);
  return { x: c * x + s * y, y: c * y - s * x };
}

export function physics(campus, venues) {
  const grid = new Map();
  const cell = (n) => Math.floor(n / 8);
  const key = (x, y) => x * 1000 + y;
  const doors = venues.map((v) => ({ ...v, open: 0 }));
  const benches = Array.from({ length: 7 }, (_, i) => {
    const y = 7 + i * 14;
    return { x: 23 - y * 0.135, y };
  });
  function add(x, y, w, d, a = 0) {
    const c = Math.cos(a),
      s = Math.sin(a);
    const dx = (Math.abs(c * w) + Math.abs(s * d)) / 2 + radius;
    const dy = (Math.abs(s * w) + Math.abs(c * d)) / 2 + radius;
    const box = { x, y, c, s, w: w / 2, d: d / 2 };
    for (let i = cell(x - dx); i <= cell(x + dx); i++)
      for (let j = cell(y - dy); j <= cell(y + dy); j++) {
        const k = key(i, j);
        if (!grid.has(k)) grid.set(k, []);
        grid.get(k).push(box);
      }
  }
  for (const [name, , , p] of campus.buildings) {
    if (venues.some((v) => v.osm === name)) continue;
    p.forEach(([x, y], i) => {
      const [u, v] = p[(i + 1) % p.length];
      add(
        (x + u) / 2,
        (y + v) / 2,
        Math.hypot(u - x, v - y),
        0.32,
        Math.atan2(v - y, u - x),
      );
    });
  }
  for (const { x, y } of benches) {
    add(x, y, 0.25, 0.25);
    add(x, y + 3.3, 1.9, 0.67);
  }
  const trees = campus.trees.filter(
    ([x, y]) =>
      !venues.some((v) => {
        const q = local({ x, y }, v);
        return (
          (q.y >= -2 && q.y < v.depth + 1 && Math.abs(q.x) < v.width / 2 + 1) ||
          (q.y >= -10 && q.y < 0 && Math.abs(q.x) < 5.5)
        );
      }),
  );
  for (const [x, y] of trees) add(x, y, 0.34, 0.34);
  for (const v of venues) {
    const c = Math.cos(v.angle),
      s = Math.sin(v.angle);
    for (const [x, y, w, d, a] of v.solids)
      add(v.x + x * c - y * s, v.y + x * s + y * c, w, d, v.angle + a);
  }
  function free(x, y) {
    for (const b of grid.get(key(cell(x), cell(y))) ?? []) {
      const dx = x - b.x,
        dy = y - b.y;
      const u = Math.max(0, Math.abs(dx * b.c + dy * b.s) - b.w);
      const v = Math.max(0, Math.abs(dy * b.c - dx * b.s) - b.d);
      if (u * u + v * v < radius * radius) return false;
    }
    for (const door of doors) {
      const p = local({ x, y }, door);
      if (
        Math.abs(p.y) < radius + 0.08 &&
        Math.abs(p.x) < 2.9 &&
        Math.abs(p.x) + radius > door.open * 1.5
      )
        return false;
    }
    return true;
  }
  function move(p, vx, vy, dt) {
    const steps = Math.max(1, Math.ceil((Math.hypot(vx, vy) * dt) / 0.1));
    const t = dt / steps;
    for (let i = 0; i < steps; i++) {
      for (const door of doors) {
        const q = local(p, door);
        const near = Math.abs(q.x) < 2.35 && Math.abs(q.y) < 3.5;
        door.open = Math.max(
          0,
          Math.min(1, door.open + t * (near ? 2.5 : -1.8)),
        );
      }
      const x = p.x + vx * t,
        y = p.y + vy * t;
      if (x >= -310 && x <= 308 && free(x, p.y)) p.x = x;
      if (y >= -155 && y <= 227 && free(p.x, y)) p.y = y;
    }
  }
  return { move, free, doors, benches, trees };
}
