import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { physics, local } from "./physics.js";

const load = (path) => JSON.parse(readFileSync(path, "utf8"));
const venues = load("venues.json");
const campus = load("map.json");
const targets = ["scott", "rec", "curl"];
const glb = readFileSync("public/campus.glb");
assert.equal(glb.toString("ascii", 0, 4), "glTF");
const doc = JSON.parse(glb.toString("utf8", 20, 20 + glb.readUInt32LE(12)));
const nodes = new Set(doc.nodes.map((n) => n.name));
let completed = 0,
  checks = 0,
  errors = 0;
const game = physics(campus, venues);
function walk(p, dx, dy, seconds, hz) {
  for (let n = 0; n < Math.round(seconds * hz); n++)
    game.move(p, dx, dy, 1 / hz);
}
for (const id of targets) {
  const v = venues.find((room) => room.id === id);
  if (!v) continue;
  try {
    assert(nodes.has(`${id}_interior`) && nodes.has(`${id}_shell`));
    assert(nodes.has(`${id}_pickup`));
    for (const sign of [-1, 1]) assert(nodes.has(`${id}_door_${sign}`));
    const c = Math.round(Math.cos(v.angle)),
      s = Math.round(Math.sin(v.angle));
    for (const hz of [15, 30, 60, 90, 120]) {
      const start = (u) => ({ x: v.x + u * c + 6 * s, y: v.y + u * s - 6 * c });
      const p = start(0);
      walk(p, -s * 3.6, c * 3.6, 4, hz);
      assert(local(p, v).y > 8, `blocked entering ${id}`);
      walk(p, s * 3.6, -c * 3.6, 4, hz);
      assert(local(p, v).y < -5.8, `blocked leaving ${id}`);
      assert.equal(game.doors.find((d) => d.id === id).open, 0);
      const wall = start(2);
      walk(wall, -s * 6, c * 6, 2, hz);
      assert(local(wall, v).y < -0.25, `passed through ${id} window`);
      checks++;
    }
    assert(
      v.solids.some(
        ([x, y]) =>
          y > 3 &&
          y < v.depth - 1 &&
          Math.abs(x) < v.width / 2 - 1 &&
          !game.free(v.x + c * x - s * y, v.y + s * x + c * y),
      ),
      `no solid furniture in ${id}`,
    );
    completed++;
  } catch (e) {
    errors++;
    console.error(id, e.message);
  }
}
const open = { x: 12, y: 54 };
walk(open, 0, 3.6, 1, 30);
assert(open.y > 57);
if (venues.length === 3) {
  const p = { x: -5, y: 33 };
  for (const [x, y] of [
    [-22, 33],
    [8.75, 33],
    [8.75, 116],
    [18, 116],
    [18, 137],
    [18, 116],
    [125, 116],
    [125, 30],
    [171, 30],
  ]) {
    const steps = Math.ceil(Math.hypot(x - p.x, y - p.y) * 10);
    walk(p, (30 * (x - p.x)) / steps, (30 * (y - p.y)) / steps, steps / 30, 30);
    assert(
      Math.hypot(x - p.x, y - p.y) < 0.02,
      `blocked at ${JSON.stringify(p)} walking to ${x},${y}`,
    );
  }
}
console.log({ completed, checks, errors });
assert.equal(errors, 0);
assert.equal(completed, Number(process.argv[2] ?? targets.length));
