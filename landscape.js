import * as T from "three";
import { mergeGeometries } from "three/addons/utils/BufferGeometryUtils.js";
import oak from "./node_modules/@dgreenheck/ez-tree/src/lib/assets/leaves/oak_color.png";
import bark from "./node_modules/@dgreenheck/ez-tree/src/lib/assets/bark/oak_color_1k.jpg";

const V = T.Vector3,
  up = new V(0, 1, 0);

export function gardens(scene, box, stone, random) {
  const mulch = new T.MeshLambertMaterial({ color: 0x432f23 });
  const positions = [],
    colors = [];
  const base = new T.Color(0x263511);
  const petal = new T.Color(0xf8cc62);
  function blade(x, y, h, a, r, tint) {
    const u = 0.017 * Math.cos(a),
      v = 0.017 * Math.sin(a);
    const X = x - Math.sin(a) * r,
      Z = -y + Math.cos(a) * r;
    positions.push(x - u, 0.17, -y - v, x + u, 0.17, -y + v, X, h, Z);
    colors.push(...base, ...base, ...tint);
    if (random() < 0.035) {
      for (let i = 0; i < 7; i++) {
        const angle = (i * Math.PI * 2) / 7;
        const dx = Math.cos(angle) * 0.04,
          dz = Math.sin(angle) * 0.04;
        positions.push(
          X,
          h,
          Z,
          X + dx - dz * 0.35,
          h + 0.02,
          Z + dz + dx * 0.35,
          X + dx + dz * 0.35,
          h + 0.02,
          Z + dz - dx * 0.35,
        );
        colors.push(...base, ...petal, ...petal);
      }
    }
  }
  const beds = [
    [9.7, 46, 7],
    [16.8, 48, 7],
    [6.6, 68, 14],
    [12.1, 73, 16],
    [4, 86, 9],
    [9.9, 88, 7],
    [-11, 39, 20],
    [-10, 82, 13],
    [23, 35, 23],
  ];
  for (const [x, y, len] of beds) {
    const a = 0.133;
    box(mulch, x, y, 0.092, 1.12, len, 0.16, a);
    for (const sign of [-1, 1]) {
      box(
        stone,
        x + 0.6 * sign * Math.cos(a),
        y + 0.6 * sign * Math.sin(a),
        0.098,
        0.11,
        len,
        0.19,
        a,
      );
      box(
        stone,
        x - Math.sin(a) * len * 0.5 * sign,
        y + Math.cos(a) * len * 0.5 * sign,
        0.098,
        1.3,
        0.1,
        0.19,
        a,
      );
    }
    for (let i = 0; i < len * 6; i++) {
      const d = (random() - 0.5) * (len - 0.4);
      const cx = x - d * Math.sin(a) + (random() - 0.5) * 0.8;
      const cy = y + d * Math.cos(a);
      const tint = new T.Color().setHSL(
        0.18 + random() * 0.07,
        0.47,
        0.34 + random() * 0.27,
      );
      const size = 0.24 + random() * 0.44;
      for (let n = 0; n < 48; n++) {
        const f = random();
        blade(
          cx,
          cy,
          0.22 + size * (1 - f * 0.72),
          random() * 6.28,
          0.06 + f * 0.42,
          tint,
        );
      }
    }
  }
  const g = new T.BufferGeometry();
  g.setAttribute("position", new T.Float32BufferAttribute(positions, 3));
  g.setAttribute("color", new T.Float32BufferAttribute(colors, 3));
  g.computeVertexNormals();
  const plants = new T.Mesh(
    g,
    new T.MeshLambertMaterial({ vertexColors: true, side: T.DoubleSide }),
  );
  plants.castShadow = plants.receiveShadow = true;
  scene.add(plants);
}

// Generate a few reusable specimens. Each limb supports smaller forks, with
// textured leaf sprays distributed along the outer third of the branches.
function specimen(random, near) {
  const wood = [],
    foliage = [];
  function limb(a, b, r, end) {
    const axis = b.clone().sub(a);
    const g = new T.CylinderGeometry(
      end,
      r,
      axis.length(),
      near ? 7 : 4,
      1,
      true,
    );
    g.applyQuaternion(
      new T.Quaternion().setFromUnitVectors(up, axis.normalize()),
    );
    g.translate(...a.clone().lerp(b, 0.5).toArray());
    wood.push(g);
  }
  function spray(center, size) {
    const g = new T.PlaneGeometry(size, size);
    g.translate(0, size * 0.38, 0);
    g.rotateZ(random() * 1.9 - 0.95);
    g.rotateX(random() * 2.4 - 1.2);
    g.rotateY(random() * 6.28);
    g.translate(...center.toArray());
    const colors = [];
    for (let i = 0; i < 4; i++) {
      const k = 0.52 + random() * 0.35 + (i < 2 ? 0.34 : 0);
      colors.push(k, k, k * 0.85);
    }
    g.setAttribute("color", new T.Float32BufferAttribute(colors, 3));
    foliage.push(g);
  }
  const base = new V(0, 0, 0);
  const trunk = new V(random() * 0.36, 3.25, random() * 0.36);
  limb(base, trunk, 0.22, 0.139);
  const top = new V(0.23, 8, 0.18);
  limb(trunk, top, 0.15, 0.028);
  for (let i = 0; i < 14; i++) {
    const a = i * 2.4 + random() * 0.6;
    const u = i / 14;
    const origin = trunk.clone().lerp(top, u * 0.86);
    const reach = (2.1 + random() * 1.15) * Math.sqrt(1 - u * 0.9);
    const end = origin
      .clone()
      .add(
        new V(Math.cos(a) * reach, 1.25 + random() * 1.2, Math.sin(a) * reach),
      );
    limb(origin, end, 0.084 - u * 0.045, 0.016);
    for (let j = 0; j < (near ? 6 : 3); j++) {
      const b = a + j * 2.4;
      const start = origin.clone().lerp(end, 0.36 + 0.64 * random());
      const tip = start
        .clone()
        .add(new V(Math.cos(b) * 0.94, 0.42 + random(), Math.sin(b) * 0.94));
      if (near) limb(start, tip, 0.028, 0.005);
      for (let n = 0; n < (near ? 8 : 2); n++) {
        const point = start.clone().lerp(tip, random());
        point.x += random() - 0.5;
        point.z += random() - 0.5;
        spray(point, (near ? 1.35 : 2.48) + random() * 0.72);
      }
    }
  }
  return [mergeGeometries(wood), mergeGeometries(foliage)];
}

export function landscape(scene, trees, texture, random, mobile) {
  const branches = new T.MeshLambertMaterial({
    map: texture(bark, 1),
    color: 0xbeb2a4,
  });
  const leaves = new T.MeshLambertMaterial({
    map: texture(oak, 1),
    alphaTest: 0.39,
    side: T.DoubleSide,
    vertexColors: true,
  });
  leaves.map.anisotropy = 2;
  const records = trees.map(([x, y]) => {
    const size = 0.68 + random() * 0.62;
    return {
      x,
      y,
      matrix: new T.Matrix4()
        .makeRotationY(random() * 6.28)
        .scale(new V(size, size, size))
        .setPosition(x, 0, -y),
      tint: new T.Color().setHSL(
        0.1 + random() * 0.1,
        0.38,
        0.64 + random() * 0.3,
      ),
    };
  });
  const groups = [false, true].map((near) =>
    specimen(random, near).map((g, i) => {
      const mesh = new T.InstancedMesh(
        g,
        i ? leaves : branches,
        records.length,
      );
      mesh.frustumCulled = false;
      mesh.castShadow = mesh.receiveShadow = true;
      scene.add(mesh);
      return mesh;
    }),
  );
  let lastX = Infinity,
    lastZ = Infinity;
  return (x, z) => {
    if (Math.hypot(lastX - x, lastZ - z) < 9) return;
    lastX = x;
    lastZ = z;
    const counts = [0, 0];
    for (const tree of records) {
      const d = Math.hypot(tree.x - x, tree.y + z);
      if (d > (mobile ? 165 : 280)) continue;
      const lod = Number(d < (mobile ? 34 : 58));
      const i = counts[lod]++;
      const [trunks, crowns] = groups[lod];
      trunks.setMatrixAt(i, tree.matrix);
      crowns.setMatrixAt(i, tree.matrix);
      crowns.setColorAt(i, tree.tint);
    }
    groups.forEach((pair, lod) =>
      pair.forEach((mesh) => {
        mesh.count = counts[lod];
        mesh.instanceMatrix.needsUpdate = true;
        if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true;
      }),
    );
  };
}
