import * as T from "three";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
import { N8AOPostPass } from "n8ao";
import {
  BloomEffect,
  EffectComposer,
  EffectPass,
  RenderPass,
  SMAAEffect,
  ToneMappingEffect,
  ToneMappingMode,
} from "postprocessing";
import data from "./map.json";
import venues from "./venues.json";
import { local, physics } from "./physics.js";
import skyURL from "./clouds.jpg";
import normals from "./brick-normal.jpg";
import { gardens, landscape } from "./landscape.js";
import brickURL from "./brick.jpg";
import grassURL from "./node_modules/@dgreenheck/ez-tree/src/app/public/grass.jpg";
import concreteURL from "./concrete.jpg";
import { controls } from "./controls.js";

const game = physics(data, venues);
const scene = new T.Scene(),
  camera = new T.PerspectiveCamera(68, 1, 0.07, 1100);
const mobile = matchMedia("(pointer:coarse)").matches;
const renderer = new T.WebGLRenderer({
  antialias: true,
  powerPreference: "high-performance",
});
document.body.append(renderer.domElement);
renderer.domElement.tabIndex = 0;
scene.add(camera);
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
scene.environment = sky;
scene.environmentIntensity = 0.44;
scene.fog = new T.FogExp2(0xd7e2e8, 0.0036);
const sun = new T.DirectionalLight(0xffe3ba, 3.9);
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
scene.add(sun, sun.target, new T.HemisphereLight(0xcddfff, 0xf6d6be, 1.54));
const matte = (color, map = null) =>
  new T.MeshLambertMaterial({ color, map, side: T.DoubleSide });
const brick = texture(brickURL, 2.9),
  concrete = texture(concreteURL, 4);
const normalMap = texture(normals, 2.9);
normalMap.colorSpace = T.NoColorSpace;
const masonry = [0xd69c88, 0xecc4ac, 0xbf8e7b].map(
  (color) =>
    new T.MeshStandardMaterial({
      color,
      map: brick,
      normalMap,
      normalScale: new T.Vector2(0.68, 0.68),
      roughness: 0.83,
      side: T.DoubleSide,
    }),
);
const stone = matte(0xe1d7c8, concrete),
  roof = matte(0x595657),
  road = matte(0x545354, concrete);
const metal = matte(0x292d2f),
  trim = matte(0xd7cbb7),
  red = matte(0xbb102b),
  white = matte(0xfff9ed);
const probe = new T.WebGLCubeRenderTarget(256, {
  generateMipmaps: true,
  minFilter: T.LinearMipmapLinearFilter,
});
const capture = new T.CubeCamera(0.3, 360, probe);
const glass = [0x253340, 0x192734, 0x475760, 0x697477].map(
  (color, i) =>
    new T.MeshPhongMaterial({
      color,
      envMap: probe.texture,
      reflectivity: [0.56, 0.48, 0.38, 0.3][i],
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
  matte(0xc9eead, texture(grassURL, 5)),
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
const seams = matte(0xb4ab9e);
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
    if (mat !== road) {
      const len = Math.hypot(X - x, Y - y);
      for (let d = 1.4; d < len; d += 2.15)
        box(seams, x + c * d, y + s * d, h + 0.001, 0.015, r * 2, 0.003, a);
      for (const side of [-1, 1]) {
        const offset = side * (r - 0.095);
        box(
          seams,
          (x + X) / 2 - s * offset,
          (y + Y) / 2 + c * offset,
          h + 0.001,
          len,
          0.021,
          0.003,
          a,
        );
      }
    }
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
  for (const [h, w, b] of [
    [0.23, 7.7, 0.43],
    [0.54, 7.35, 0.2],
    [2.16, 7.22, 0.23],
    [22.34, 7.07, 0.22],
    [22.85, 7.35, 0.31],
  ]) {
    box(stone, 4.23, 106.68, h, w, w, b, 0.124);
  }
  for (let j = 0; j < 4; j++) {
    const a = 0.124 + (j * Math.PI) / 2,
      s = Math.sin(a),
      c = Math.cos(a);
    const band = (m, u, v, h, w, d, b) =>
      box(m, 4.23 + c * u + s * v, 106.68 + s * u - c * v, h, w, d, b, a);
    for (let k = -2; k <= 2; k++)
      band(stone, k * 1.38, 3.39, 1.33, 1.36, 0.19, 1.42);
    band(metal, 0, 3.38, 19.5, 5.48, 0.18, 5.48);
    panel(clock, 4.23 + 3.49 * s, 106.68 - 3.49 * c, 19.5, 5.25, 5.25, a);
    for (const side of [-1, 1]) {
      band(stone, 3.14 * side, 3.36, 9.45, 0.28, 0.27, 14.15);
      band(trim, 3.14 * side, 3.36, 19.5, 0.3, 0.27, 5.4);
    }
    if (j % 2 === 0) {
      band(metal, 0, 3.37, 9.2, 5.45, 0.17, 12.76);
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
      panel(screen, 4.23 + 3.48 * s, 106.68 - 3.48 * c, 9.2, 5.1, 12.4, a);
    }
  }
  box(trim, 4.23, 106.68, 16.5, 6.95, 6.95, 0.35, 0.124);
}
for (const [name, floors, type, p] of data.buildings) {
  if (venues.some((v) => v.osm === name)) continue;
  const isClock = name.includes("Davis Tower");
  const modern = type === "dormitory" && floors >= 6 && floors < 10;
  const h = isClock
    ? 22.86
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
      n = Math.max(1, Math.round(len / 3.48)),
      bay = len / n;
    detail(trim, len / 2, 0, floor + 0.2, len, 0.46, 0.29);
    if (len > 24) {
      detail(roof, len * 0.48, -6, h + 0.54, 7, 3.5, 1.1);
      detail(stone, len * 0.48, -6, h + 1.1, 7.15, 3.65, 0.16);
      for (let j = -1; j <= 1; j++)
        detail(metal, len * 0.48 + 2 * j, -6, h + 1.21, 1.45, 1.45, 0.15);
    }
    if (modern) {
      detail(trim, len / 2, 0, h - 0.84, len, 0.48, 0.18);
      detail(mat, len / 2, 0.11, h - 0.48, len, 0.53, 0.52);
      detail(trim, len / 2, 0.14, h + 0.12, len + 0.12, 0.88, 0.13);
    }
    for (let j = 0; j < n; j++) {
      const u = bay * (j + 0.5);
      if (modern) {
        const pier = bay * j + 0.22;
        detail(mat, pier, 0.15, h / 2, 0.54, 0.62, h - 0.25);
        detail(trim, pier, 0.15, 1, 0.62, 0.76, 2);
        detail(trim, pier, 0.15, h - 0.92, 0.67, 0.76, 0.22);
      }
      for (let k = 0; k < floors; k++) {
        const lobby = k === 0;
        const w = bay * (lobby ? 0.9 : floors > 9 ? 0.8 : 0.57),
          b = floor * (lobby ? 0.88 : 0.57),
          z = (k + 0.54) * floor;
        detail(metal, u, 0.079, z, w + 0.16, 0.18, b + 0.16);
        detail(
          glass[lobby ? 0 : Math.floor(random() * 4)],
          u,
          0.18,
          z,
          w,
          0.044,
          b,
        );
        if (!lobby && modern) {
          detail(metal, u, 0.212, z + b * 0.23, w, 0.098, 0.063);
          for (const side of [-1, 1])
            detail(
              mat,
              u + side * (w / 2 + 0.17),
              0.125,
              z,
              0.19,
              0.43,
              b + 0.24,
            );
          detail(mat, u, 0.12, z + b / 2 + 0.17, w + 0.55, 0.42, 0.24);
        }
        if (lobby) {
          detail(metal, u, 0.21, z - b / 2 + 0.08, w, 0.105, 0.14);
          if (k === 0 && j === Math.floor(n / 2) && len > 19) {
            for (const side of [-1, 1]) {
              detail(trim, u + side * 0.11, 0.32, 1.19, 0.035, 0.052, 0.57);
              detail(metal, u + side * 0.87, 0.245, 1.25, 0.083, 0.16, 2.5);
            }
          }
        }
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
const updateTrees = landscape(scene, game.trees, texture, random, mobile);
gardens(scene, box, stone, random);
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
const ao = new T.InstancedMesh(plane, shadow, game.trees.length);
scene.add(ao);
game.trees.forEach(([x, y], i) => {
  const size = 7 + random() * 7;
  dummy.position.set(x, 0.046, -y);
  dummy.rotation.set(-Math.PI / 2, 0, 0);
  dummy.scale.setScalar(size * 0.68);
  dummy.updateMatrix();
  ao.setMatrixAt(i, dummy.matrix);
});
const wood = matte(0x995d36);
for (const { x, y } of game.benches) {
  for (const [top, bottom, h, z] of [
    [0.059, 0.101, 4.91, 2.46],
    [0.14, 0.22, 0.54, 0.27],
    [0.36, 0.28, 0.1, 4.97],
    [0.28, 0.17, 0.24, 4.8],
    [0.35, 0.23, 0.08, 5.05],
  ]) {
    const post = mesh(
      new T.CylinderGeometry(top, bottom, h, 16),
      z === 4.8 ? white : metal,
    );
    post.position.set(x, z, -y);
  }
  for (const z of [2.86, 4.6]) box(metal, x + 0.5, y, z, 1.08, 0.052, 0.047);
  box(red, x + 0.5, y, 3.73, 0.89, 0.055, 1.7);
  panel(banner, x + 0.5, y - 0.035, 3.78, 0.85, 1, 0);
  for (let k = 0; k < 4; k++)
    box(wood, x, y + 3.55, 0.68 + k * 0.107, 1.9, 0.068, 0.085);
  for (let j = 0; j < 5; j++)
    box(wood, x, y + 3 + j * 0.12, 0.53, 1.9, 0.104, 0.08);
  for (const side of [-1, 1]) {
    box(metal, x + side * 0.7, y + 3.24, 0.26, 0.1, 0.56, 0.5);
    box(metal, x + side * 0.7, y + 3.62, 0.72, 0.064, 0.064, 0.65);
    box(metal, x + side * 0.9, y + 3.26, 0.73, 0.055, 0.58, 0.055);
    box(metal, x + side * 0.9, y + 3.04, 0.62, 0.055, 0.055, 0.23);
  }
}
const cube = new T.BoxGeometry(),
  windows = [];
for (const [mat, ms] of batches) {
  let material = mat;
  // Use metres on pilasters instead of stretching one UV tile up seven floors.
  if (masonry.includes(mat) || mat === stone) {
    const tile = mat.clone();
    tile.onBeforeCompile = (shader) => {
      shader.vertexShader = shader.vertexShader.replace(
        "#include <uv_vertex>",
        `
       #include <uv_vertex>
       vec3 extent=vec3(length(instanceMatrix[0].xyz),length(instanceMatrix[1].xyz),length(instanceMatrix[2].xyz));
       vec2 metres=abs(normal.y)>.5?extent.xz:abs(normal.x)>.5?extent.zy:extent.xy;
       vMapUv*=metres;
       #ifdef USE_NORMALMAP
         vNormalMapUv*=metres;
       #endif
     `,
      );
    };
    material = tile;
  }
  // Let the camera and sun cull distant blocks independently.
  const cells = new Map();
  for (const m of ms) {
    const id =
      ms.length < 800
        ? 0
        : Math.floor(m.elements[12] / 100) * 100 +
          Math.floor(m.elements[14] / 100);
    if (!cells.has(id)) cells.set(id, []);
    cells.get(id).push(m);
  }
  for (const cell of cells.values()) {
    const group = new T.InstancedMesh(cube, material, cell.length);
    cell.forEach((m, i) => group.setMatrixAt(i, m));
    group.castShadow = !glass.includes(mat);
    if (glass.includes(mat)) windows.push(group);
    group.receiveShadow = true;
    scene.add(group);
  }
}
const lights = Array.from({ length: 4 }, () => {
  const light = new T.SpotLight(0xffe5c3, 0, 19, 1.29, 0.78, 2);
  scene.add(light, light.target);
  return light;
});
let holding;
function pickup(item, id) {
  if (holding) holding.item.visible = false;
  camera.attach(item);
  const distance = { scott: 0.5, rec: 0.29, curl: 0.77 }[id];
  const start = item.position.clone();
  const rotation = item.quaternion.clone();
  const goal = new T.Quaternion().setFromEuler(
    new T.Euler(id === "scott" ? 0.39 : 0.07, -0.24, -0.08),
  );
  holding = {
    item,
    time: 0,
    update(dt) {
      this.time += dt;
      const t = T.MathUtils.smootherstep(this.time, 0, 0.46);
      const drop = T.MathUtils.smoothstep(this.time, 1.8, 2.35);
      const x = Math.min(0.29, camera.aspect * 0.29);
      const y = id === "curl" ? -0.49 : -0.285;
      item.position
        .set(x * distance, (y - drop) * distance, -distance)
        .lerp(start, 1 - t);
      item.quaternion.slerpQuaternions(rotation, goal, t);
      if (drop === 1) {
        item.visible = false;
        holding = null;
      }
    },
  };
}
const doorParts = [];
let move;
new GLTFLoader().load(
  "/campus.glb",
  ({ scene: model }) => {
    model.traverse((o) => {
      if (!o.isMesh) return;
      o.castShadow =
        !o.material.transparent && !o.parent.name.includes("_door_");
      o.receiveShadow = true;
      if (o.material.transparent) {
        o.material.depthWrite = false;
        o.material.side = T.DoubleSide;
      }
      if (o.material.name === "curtain") {
        o.material = new T.MeshPhongMaterial({
          color: 0x28425b,
          transparent: true,
          opacity: 0.75,
          depthWrite: false,
          envMap: probe.texture,
          combine: T.MixOperation,
          reflectivity: 0.59,
        });
        windows.push(o);
      }
      if (o.material.name === "brick") {
        o.material.normalMap = normalMap;
        o.material.normalScale.set(0.56, 0.56);
      }
      if (o.material.name === "window") {
        o.material.envMap = probe.texture;
        o.material.envMapIntensity = 0.82;
        windows.push(o);
      }
      if (o.material.map) o.material.map.anisotropy = 4;
    });
    for (const v of game.doors) {
      for (const side of [-1, 1]) {
        const node = model.getObjectByName(`${v.id}_door_${side}`);
        doorParts.push({ v, node, origin: node.position.clone(), side });
      }
      const contacts = new T.InstancedMesh(plane, shadow, v.solids.length);
      let count = 0;
      for (const [x, y, w, d, a] of v.solids) {
        if (y < 0.4 || y >= v.depth - 1 || Math.abs(x) >= v.width / 2) continue;
        dummy.position.set(
          v.x + x * Math.cos(v.angle) - y * Math.sin(v.angle),
          0.069,
          -v.y - x * Math.sin(v.angle) - y * Math.cos(v.angle),
        );
        dummy.rotation.set(-Math.PI / 2, v.angle + a, 0, "YXZ");
        dummy.scale.set(w + 0.7, d + 0.7, 1);
        dummy.updateMatrix();
        contacts.setMatrixAt(count++, dummy.matrix);
      }
      contacts.count = count;
      scene.add(contacts);
    }
    scene.add(model);
    move = controls(camera, renderer.domElement, game, (id) =>
      pickup(model.getObjectByName(`${id}_pickup`), id),
    );
    document.querySelector("#loading").hidden = true;
  },
  undefined,
  () => {
    document.querySelector("#loading").textContent =
      "Campus model unavailable. Reload to try again.";
  },
);
let last = performance.now(),
  sx = Infinity,
  sz = Infinity;
const quality = document.querySelector("#quality");
let composer;
function configureQuality(high) {
  if (high && !composer) {
    composer = new EffectComposer(renderer, {
      frameBufferType: T.HalfFloatType,
    });
    composer.addPass(new RenderPass(scene, camera));
    const ao = new N8AOPostPass(scene, camera, innerWidth, innerHeight);
    ao.setQualityMode("Low");
    Object.assign(ao.configuration, {
      halfRes: true,
      aoRadius: 1.4,
      intensity: 2.7,
      distanceFalloff: 0.65,
      gammaCorrection: false,
    });
    composer.addPass(ao);
    const bloom = new BloomEffect({
      intensity: 0.14,
      luminanceThreshold: 1.5,
      mipmapBlur: true,
    });
    const tone = new ToneMappingEffect({ mode: ToneMappingMode.ACES_FILMIC });
    composer.addPass(new EffectPass(camera, bloom, tone, new SMAAEffect()));
  }
  quality.setAttribute("aria-pressed", String(high));
  quality.textContent = high ? "Cinematic" : "Performance";
}
configureQuality(!mobile && renderer.extensions.has("EXT_color_buffer_float"));
quality.onclick = () =>
  configureQuality(quality.getAttribute("aria-pressed") !== "true");
function resize() {
  camera.aspect = innerWidth / innerHeight;
  camera.updateProjectionMatrix();
  renderer.setPixelRatio(Math.min(devicePixelRatio, mobile ? 1.25 : 1.5));
  renderer.setSize(innerWidth, innerHeight);
  composer?.setSize(innerWidth, innerHeight);
}
resize();
T.DefaultLoadingManager.onLoad = () => {
  sx = Infinity;
};
window.addEventListener("resize", resize);
renderer.setAnimationLoop((now) => {
  if (!move) return;
  const dt = Math.min(0.08, (now - last) / 1000);
  move(dt);
  holding?.update(dt);
  last = now;
  const { x, z } = camera.position;
  for (const { v, node, origin, side } of doorParts) {
    node.position.x = origin.x + side * 1.5 * v.open * Math.cos(v.angle);
    node.position.z = origin.z - side * 1.5 * v.open * Math.sin(v.angle);
  }
  const room = venues.find((v) => {
    const p = local({ x, y: -z }, v);
    return p.y > -24 && p.y < v.depth + 8 && Math.abs(p.x) < v.width / 2 + 6;
  });
  lights.forEach((light, i) => {
    if (!room) {
      light.intensity = 0;
      return;
    }
    const u = (i % 2 ? 1 : -1) * room.width * 0.18,
      v = room.depth * (i < 2 ? 0.23 : 0.68);
    light.position.set(
      room.x + u * Math.cos(room.angle) - v * Math.sin(room.angle),
      Math.min(room.height - 0.45, 5),
      -room.y - u * Math.sin(room.angle) - v * Math.cos(room.angle),
    );
    light.target.position.set(light.position.x, 0, light.position.z);
    light.intensity = 76;
  });
  updateTrees(x, z);
  if (Math.hypot(sx - x, sz - z) > 32) {
    sx = x;
    sz = z;
    sun.target.position.set(x, 0, z);
    sun.position.set(x + 37, 122, z + 145);
    renderer.shadowMap.needsUpdate = true;
    for (const window of windows) window.visible = false;
    capture.position.set(x, 5, z);
    capture.update(renderer, scene);
    for (const window of windows) window.visible = true;
  }
  if (quality.getAttribute("aria-pressed") === "true") composer.render(dt);
  else renderer.render(scene, camera);
});
