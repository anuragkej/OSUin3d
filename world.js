import * as T from "three";
import data from "./map.json";
import skyURL from "./sky.jpg";
import brickURL from "./brick.jpg";
import grassURL from "./grass.jpg";
import concreteURL from "./concrete.jpg";
import { controls } from "./controls.js";

const scene = new T.Scene(),
  camera = new T.PerspectiveCamera(68, 1, 0.07, 1100);
const mobile = matchMedia("(pointer:coarse)").matches;
const renderer = new T.WebGLRenderer({
  antialias: true,
  powerPreference: "high-performance",
});
document.body.append(renderer.domElement);
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = T.PCFSoftShadowMap;
renderer.shadowMap.autoUpdate = false;
let seed = 913;
const random = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const loader = new T.TextureLoader();
function texture(url, size) {
  const t = loader.load(url);
  t.colorSpace = T.SRGBColorSpace;
  t.wrapS = t.wrapT = T.RepeatWrapping;
  t.repeat.set(1 / size, 1 / size);
  t.anisotropy = 8;
  return t;
}
const sky = texture(skyURL, 1);
sky.mapping = T.EquirectangularReflectionMapping;
scene.background = sky;
scene.fog = new T.FogExp2(0xd7e2e8, 0.0036);
const sun = new T.DirectionalLight(0xffebcb, 2.45);
sun.castShadow = true;
sun.shadow.mapSize.setScalar(mobile ? 1536 : 4096);
Object.assign(sun.shadow.camera, {
  left: -92,
  right: 92,
  bottom: -92,
  top: 92,
  near: 1,
  far: 460,
});
sun.shadow.camera.updateProjectionMatrix();
sun.shadow.normalBias = 0.055;
sun.shadow.bias = -0.00012;
scene.add(sun, sun.target, new T.HemisphereLight(0xe2efff, 0xffe2ce, 1.64));
const matte = (color, map = null) =>
  new T.MeshLambertMaterial({ color, map, side: T.DoubleSide });
const brick = texture(brickURL, 2.9),
  concrete = texture(concreteURL, 4);
const masonry = [0xcd9985, 0xecc4ac, 0xb48b7e].map((c) => matte(c, brick));
const stone = matte(0xe1d7c8, concrete),
  roof = matte(0x595657),
  road = matte(0x545354, concrete);
const metal = matte(0x292d2f),
  trim = matte(0xd7cbb7),
  red = matte(0xbb102b),
  white = matte(0xfff9ed);
const glass = [0x304453, 0x192734, 0x516670, 0x7a8383].map(
  (color, i) =>
    new T.MeshPhongMaterial({
      color,
      envMap: sky,
      reflectivity: [0.14, 0.085, 0.18, 0.12][i],
      combine: T.MixOperation,
      shininess: 65,
    }),
);
const batches = new Map(),
  dummy = new T.Object3D();
// Map coordinates are metres east and north; Three looks down -Z.
function box(mat, x, y, h, w, d, height, a = 0) {
  dummy.position.set(x, h, -y);
  dummy.rotation.set(0, a, 0);
  dummy.scale.set(w, height, d);
  dummy.updateMatrix();
  if (!batches.has(mat)) batches.set(mat, []);
  batches.get(mat).push(dummy.matrix.clone());
}
function mesh(g, m, shadow = true) {
  const o = new T.Mesh(g, m);
  o.receiveShadow = true;
  o.castShadow = shadow;
  scene.add(o);
  return o;
}
const surfaces = new Map();
function tri(mat, a, b, c) {
  if (!surfaces.has(mat)) surfaces.set(mat, []);
  surfaces.get(mat).push(...a, ...b, ...c);
}
function flat(mat, p, h) {
  const pts = p.map(([x, y]) => new T.Vector2(x, y));
  const v = p.map(([x, y]) => [x, h, -y, x, y]);
  for (const [a, b, c] of T.ShapeUtils.triangulateShape(pts, []))
    tri(mat, v[a], v[b], v[c]);
}
flat(
  matte(0xacc284, texture(grassURL, 8)),
  [
    [-800, -800],
    [800, -800],
    [800, 800],
    [-800, 800],
  ],
  0,
);
const paved = matte(0xfff6ed, concrete),
  plaza = matte(0xdfc1a8, concrete);
flat(
  plaza,
  [
    [-8, 94],
    [14, 92],
    [21, 119],
    [-9, 120],
  ],
  0.038,
);
for (const [kind, area, oak, p] of data.paths) {
  const w =
    {
      footway: 2.7,
      path: 2.3,
      pedestrian: 5,
      steps: 2.5,
      cycleway: 3,
      service: 5,
      residential: 7,
      tertiary: 12,
      secondary: 15,
      primary: 19,
    }[kind] || 6;
  const mat =
    oak || area ? plaza : w < 5 || kind === "pedestrian" ? paved : road;
  const h = area ? 0.018 : oak ? 0.035 : mat === road ? 0.012 : 0.027;
  if (area) {
    flat(mat, p, h);
    continue;
  }
  for (let i = 1; i < p.length; i++) {
    const [x, y] = p[i - 1],
      [X, Y] = p[i],
      a = Math.atan2(Y - y, X - x),
      s = Math.sin(a),
      c = Math.cos(a),
      r = oak ? 3.5 : w / 2;
    const v = (u, l, k) => [u + c * 0.34 * k, l + s * 0.34 * k];
    const [u, l] = v(x, y, -1),
      [U, L] = v(X, Y, 1);
    flat(
      mat,
      [
        [u - s * r, l + c * r],
        [u + s * r, l - c * r],
        [U + s * r, L - c * r],
        [U - s * r, L + c * r],
      ],
      h,
    );
  }
}
const court = matte(0xa96247),
  sand = matte(0xe6d2ad);
for (const [sport, p] of data.courts) {
  flat(sport === "basketball" ? court : sand, p, 0.04);
  for (let i = 1; i < p.length; i++) {
    const [x, y] = p[i - 1],
      [X, Y] = p[i];
    box(
      white,
      (x + X) / 2,
      (y + Y) / 2,
      0.05,
      Math.hypot(X - x, Y - y),
      0.11,
      0.015,
      Math.atan2(Y - y, X - x),
    );
  }
}
function paint(size, draw, height = size) {
  const canvas = document.createElement("canvas");
  canvas.width = size;
  canvas.height = height;
  draw(canvas.getContext("2d"), size);
  const t = new T.CanvasTexture(canvas);
  t.colorSpace = T.SRGBColorSpace;
  return t;
}
function panel(map, x, y, h, w, d, a) {
  const o = mesh(
    new T.PlaneGeometry(w, d),
    new T.MeshBasicMaterial({ map }),
    false,
  );
  o.rotation.y = a;
  o.position.set(x, h, -y);
}
const clock = paint(512, (c) => {
  c.fillStyle = "#f5efe3";
  c.fillRect(0, 0, 512, 512);
  c.translate(256, 256);
  c.fillStyle = c.strokeStyle = "#22282c";
  c.lineWidth = 15;
  c.beginPath();
  c.arc(0, 0, 232, 0, 7);
  c.stroke();
  for (let k = 0; k < 60; k++) {
    c.fillRect(-3, -216, 6, k % 5 ? 10 : 33);
    c.rotate(Math.PI / 30);
  }
  c.rotate(-1);
  c.fillRect(-9, -135, 18, 157);
  c.rotate(2);
  c.fillRect(-6, -181, 12, 203);
});
const banner = paint(512, (c) => {
  c.fillStyle = "#ae0824";
  c.fillRect(0, 0, 512, 512);
  c.fillStyle = "white";
  c.textAlign = "center";
  c.font = "bold 128px Georgia";
  c.fillText("OHIO", 256, 227);
  c.fillText("STATE", 256, 350);
});
function tower() {
  box(trim, 4.23, 106.68, 1.1, 7, 7, 2.2, 0.124);
  for (let j = 0; j < 4; j++) {
    const a = 0.124 + (j * Math.PI) / 2,
      s = Math.sin(a),
      c = Math.cos(a);
    panel(clock, 4.23 + 3.38 * s, 106.68 - 3.38 * c, 19.5, 5.25, 5.25, a);
    if (j % 2 === 0) {
      const screen = paint(
        512,
        (c) => {
          c.fillStyle = "#a30620";
          c.fillRect(0, 0, 512, 1240);
          c.drawImage(banner.image, 0, 364);
          c.fillStyle = "#f8eeee";
          c.textAlign = "center";
          c.font = "32px Georgia";
          c.fillText("THE OHIO STATE UNIVERSITY", 256, 1140, 460);
          c.fillRect(56, 101, 400, 5);
          c.fillRect(56, 1175, 400, 5);
        },
        1240,
      );
      panel(screen, 4.23 + 3.38 * s, 106.68 - 3.38 * c, 9.2, 5.1, 12.4, a);
    }
  }
  box(trim, 4.23, 106.68, 16.5, 6.95, 6.95, 0.35, 0.124);
}
for (const [name, floors, type, p] of data.buildings) {
  const isClock = name.includes("Davis Tower"),
    rec = name === "North Recreation Center",
    scott = name === "Scott House";
  const modern = type === "dormitory" && floors >= 6 && floors < 10;
  const h = isClock
    ? 22.86
    : rec
      ? 15
      : floors * (type === "university" ? 4.05 : 3.22) + 1.1;
  const mat = type === "parking" ? stone : masonry[Math.floor(random() * 3)];
  flat(roof, p, h);
  if (isClock) tower();
  if (T.ShapeUtils.isClockWise(p.map(([x, y]) => new T.Vector2(x, y))))
    p.reverse();
  for (let i = 0; i < p.length; i++) {
    const [x, y] = p[i],
      [X, Y] = p[(i + 1) % p.length],
      len = Math.hypot(X - x, Y - y),
      a = Math.atan2(Y - y, X - x);
    const c = Math.cos(a),
      s = Math.sin(a);
    const detail = (m, u, v, z, w, d, b) =>
      box(m, x + c * u + s * v, y + s * u - c * v, z, w, d, b, a);
    const A = [x, 0, -y, 0, 0],
      B = [X, 0, -Y, len, 0],
      C = [X, h, -Y, len, h],
      D = [x, h, -y, 0, h];
    tri(mat, A, B, C);
    tri(mat, A, C, D);
    detail(trim, len / 2, 0, h, len + 0.13, 0.44, 0.27);
    if (isClock || !name || len < 2.6) continue;
    detail(stone, len / 2, 0, 0.35, len, 0.3, 0.7);
    const floor = (h - 0.65) / floors,
      n = Math.max(1, Math.round(len / (rec ? 2.15 : 3.48))),
      bay = len / n;
    detail(trim, len / 2, 0, floor + 0.2, len, 0.46, 0.29);
    if (len > 24) {
      detail(roof, len * 0.48, -6, h + 0.54, 7, 3.5, 1.1);
      detail(stone, len * 0.48, -6, h + 1.1, 7.15, 3.65, 0.16);
      for (let j = -1; j <= 1; j++)
        detail(metal, len * 0.48 + 2 * j, -6, h + 1.21, 1.45, 1.45, 0.15);
    }
    if (modern) detail(trim, len / 2, 0, h - 0.84, len, 0.48, 0.18);
    for (let j = 0; j < n; j++) {
      const u = bay * (j + 0.5);
      if (modern && j % 2 === 0)
        detail(mat, bay * j, 0.05, h / 2, 0.45, 0.42, h - 0.4);
      for (let k = 0; k < floors; k++) {
        const lobby = rec || k === 0 || (scott && k === 1);
        const w = bay * (lobby ? 0.9 : floors > 9 ? 0.8 : 0.57),
          b = floor * (lobby ? 0.88 : 0.57),
          z = (k + 0.54) * floor;
        detail(metal, u, 0.079, z, w + 0.16, 0.18, b + 0.16);
        detail(glass[Math.floor(random() * 4)], u, 0.18, z, w, 0.044, b);
        if (lobby || modern) detail(metal, u, 0.22, z, 0.065, 0.09, b);
        if (lobby) detail(metal, u, 0.22, z + b * 0.24, w, 0.09, 0.09);
        else detail(trim, u, 0.135, z - b * 0.5 - 0.08, w + 0.28, 0.38, 0.14);
      }
    }
    if (len > 19 && type !== "parking") {
      const u = bay * (Math.floor(n / 2) + 0.5);
      detail(metal, u, 1.26, 3.12, 5, 2.7, 0.17);
      detail(trim, u, 2.6, 3.15, 5, 0.1, 0.22);
      for (const side of [-1, 1])
        detail(metal, u + 2.23 * side, 2.35, 1.55, 0.12, 0.12, 3.1);
      const sign = paint(
        512,
        (c) => {
          c.fillStyle = "#262928";
          c.fillRect(0, 0, 512, 512);
          c.fillStyle = "#be1435";
          c.fillRect(0, 0, 22, 512);
          c.fillStyle = "white";
          c.textAlign = "center";
          c.font = "bold 34px Arial";
          c.fillText(name, 263, 46, 460);
        },
        72,
      );
      panel(sign, x + c * u + s * 2.68, y + s * u - c * 2.68, 3.46, 5, 0.69, a);
    }
  }
}
for (const [mat, v] of surfaces) {
  const g = new T.BufferGeometry(),
    buf = new T.InterleavedBuffer(new Float32Array(v), 5);
  g.setAttribute("position", new T.InterleavedBufferAttribute(buf, 3, 0));
  g.setAttribute("uv", new T.InterleavedBufferAttribute(buf, 2, 3));
  g.computeVertexNormals();
  mesh(g, mat, mat !== road && mat !== paved && mat !== plaza);
}
// Branch silhouettes are generated once and shared by all the trees.
function canopy(hue) {
  return paint(1024, (c) => {
    function branch(x, y, a, l, r, depth) {
      const X = x + Math.sin(a) * l,
        Y = y - Math.cos(a) * l;
      c.strokeStyle = "#514339";
      c.lineWidth = r;
      c.beginPath();
      c.moveTo(x, y);
      c.lineTo(X, Y);
      c.stroke();
      if (depth) {
        for (const turn of [-1, 0, 1])
          branch(
            X,
            Y,
            a * 0.78 + turn * (0.42 + random() * 0.66),
            l * (0.58 + random() * 0.19),
            r * 0.62,
            depth - 1,
          );
      } else {
        for (let k = 0; k < 118; k++) {
          const u = X + (random() + random() - 1) * 78,
            v = Y + (random() + random() - 1) * 68;
          c.fillStyle = `hsl(${hue + random() * 26},${35 + random() * 32}%,${17 + (Y - v) * 0.22 + random() * 26}%)`;
          c.beginPath();
          c.ellipse(u, v, 4 + random() * 7, 4, random() * 3, 0, 7);
          c.fill();
        }
      }
    }
    c.translate(512, 685);
    c.scale(0.66, 0.92);
    c.translate(-512, -685);
    for (let i = -2; i <= 2; i++) branch(512, 915, i * 0.32, 236, 15, 5);
  });
}
const bark = matte(0x59483a);
const shadow = new T.MeshBasicMaterial({
  transparent: true,
  depthWrite: false,
  map: paint(64, (c) => {
    const g = c.createRadialGradient(32, 32, 0, 32, 32, 32);
    g.addColorStop(0, "#151706bb");
    g.addColorStop(1, "#15170600");
    c.fillStyle = g;
    c.fillRect(0, 0, 64, 64);
  }),
});
const plane = new T.PlaneGeometry();
const ao = new T.InstancedMesh(plane, shadow, data.trees.length);
scene.add(ao);
for (let k = 0; k < 3; k++) {
  const leaves = matte(0xffffff, canopy(60 + k * 11));
  leaves.alphaTest = 0.38;
  const trees = new T.InstancedMesh(
    plane,
    leaves,
    4 * Math.ceil(data.trees.length / 3),
  );
  let count = 0;
  data.trees.forEach(([x, y], i) => {
    if (i % 3 !== k) return;
    const size = 7 + random() * 7;
    box(bark, x, y, 1.84, size * 0.021, size * 0.021, 3.8);
    dummy.position.set(x, 0.046, -y);
    dummy.rotation.set(-Math.PI / 2, 0, 0);
    dummy.scale.setScalar(size * 0.68);
    dummy.updateMatrix();
    ao.setMatrixAt(i, dummy.matrix);
    dummy.position.y = 1.55 + size / 2;
    dummy.scale.setScalar(size);
    for (let j = 0; j < 3; j++) {
      dummy.rotation.set(0, (j * Math.PI) / 3 + i, 0);
      dummy.updateMatrix();
      trees.setMatrixAt(count++, dummy.matrix);
    }
    dummy.rotation.set(-Math.PI / 2, i, 0);
    dummy.scale.setScalar(size * 0.77);
    dummy.position.y += size * 0.08;
    dummy.updateMatrix();
    trees.setMatrixAt(count++, dummy.matrix);
  });
  trees.count = count;
  trees.castShadow = trees.receiveShadow = true;
  scene.add(trees);
}
for (let i = 0; i < 7; i++) {
  const y = 7 + i * 14,
    x = 23 - y * 0.135;
  box(metal, x, y, 2.45, 0.135, 0.135, 4.9);
  box(metal, x, y, 5, 0.68, 0.68, 0.12);
  box(white, x, y, 4.83, 0.31, 0.31, 0.24);
  box(red, x + 0.5, y, 3.73, 0.89, 0.055, 1.7);
  panel(banner, x + 0.5, y - 0.035, 3.78, 0.85, 1, 0);
  const wood = matte(0x995d36);
  for (let j = 0; j < 5; j++)
    box(wood, x, y + 3 + j * 0.12, 0.53, 1.9, 0.104, 0.08);
  for (const side of [-1, 1])
    box(metal, x + side * 0.7, y + 3.24, 0.26, 0.1, 0.56, 0.5);
}
const cube = new T.BoxGeometry();
for (const [mat, ms] of batches) {
  const group = new T.InstancedMesh(cube, mat, ms.length);
  ms.forEach((m, i) => group.setMatrixAt(i, m));
  group.castShadow = !glass.includes(mat);
  group.receiveShadow = true;
  scene.add(group);
}
const move = controls(camera, renderer.domElement, data.buildings);
let last = performance.now(),
  sx = Infinity,
  sz = Infinity;
function resize() {
  camera.aspect = innerWidth / innerHeight;
  camera.updateProjectionMatrix();
  renderer.setPixelRatio(Math.min(devicePixelRatio, mobile ? 1.25 : 1.5));
  renderer.setSize(innerWidth, innerHeight);
}
resize();
window.addEventListener("resize", resize);
renderer.setAnimationLoop((now) => {
  move(Math.min(0.08, (now - last) / 1000));
  last = now;
  const { x, z } = camera.position;
  if (Math.hypot(sx - x, sz - z) > 32) {
    sx = x;
    sz = z;
    sun.target.position.set(x, 0, z);
    sun.position.set(x + 64, 145, z + 105);
    renderer.shadowMap.needsUpdate = true;
  }
  renderer.render(scene, camera);
});
