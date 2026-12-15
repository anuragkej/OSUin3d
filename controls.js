import { MathUtils } from "three";

const locations = [
  ["Scott & Blackburn", 13, 42, -0.14, 0.105],
  ["Davis Tower", 7, 78, -0.1, 0.31],
  ["North Rec", 19, 113, 0, 0.29],
  ["Oak Walk", 51, 115, 1.62, 0.08],
  ["Curl Market", 198, 34, -1.58, 0.12],
  ["Torres House", -7, 195, -0.79, 0.26],
  ["Woodruff Avenue", 14, -16, 0.02, 0.1],
];
const $ = (id) => document.getElementById(id);
const clamp = MathUtils.clamp;

function inside(x, y, p) {
  let hit = false;
  for (let i = 0, j = p.length - 1; i < p.length; j = i++) {
    const [a, b] = p[i],
      [c, d] = p[j];
    if (b > y !== d > y && x < ((c - a) * (y - b)) / (d - b) + a) hit = !hit;
  }
  return hit;
}
export function controls(camera, canvas, buildings) {
  const walls = buildings.map(([, , , p]) => {
    const x = p.map((v) => v[0]),
      y = p.map((v) => v[1]);
    return {
      p,
      left: Math.min(...x),
      right: Math.max(...x),
      top: Math.max(...y),
      bottom: Math.min(...y),
    };
  });
  function clear(x, y) {
    return !walls.some(
      (w) =>
        x >= w.left &&
        x <= w.right &&
        y >= w.bottom &&
        y <= w.top &&
        inside(x, y, w.p),
    );
  }
  let x,
    y,
    height,
    yaw,
    pitch,
    flying = false,
    ground,
    fov = 68;
  const places = $("places"),
    fly = $("fly"),
    tips = $("tips"),
    keys = new Set();
  function mode(next) {
    flying = next;
    fly.textContent = flying ? "Walk" : "Aerial";
    fly.classList.toggle("on", flying);
    if (flying) {
      ground = [x, y];
      height = 80;
      pitch = -0.86;
    } else {
      if (!clear(x, y)) [x, y] = ground;
      height = 1.68;
      pitch = 0.1;
    }
  }
  function jump() {
    const [, east, north, angle, tilt] = locations[places.selectedIndex];
    x = east;
    y = north;
    ground = [x, y];
    mode(false);
    yaw = angle;
    pitch = tilt;
    fov = 68;
  }
  for (const [name] of locations) places.add(new Option(name));
  places.onchange = () => {
    jump();
    places.blur();
  };
  jump();
  fly.onclick = () => mode(!flying);
  $("zoom").onclick = () => {
    fov = fov < 55 ? 68 : 30;
  };
  $("help").onclick = () => {
    tips.textContent = matchMedia("(pointer:coarse)").matches
      ? "Move with the pad. Drag the scene to look around. Tap Zoom for a closer view."
      : "WASD / arrows: move · Drag: look · Shift: run · Scroll: zoom · F: aerial · Q/E: altitude";
    tips.style.display = tips.style.display === "block" ? "none" : "block";
  };
  window.addEventListener("keydown", (e) => {
    if (e.target === places || e.metaKey || e.ctrlKey) return;
    if (!e.repeat && e.code === "KeyF") mode(!flying);
    keys.add(e.code);
    if (keys.size) tips.style.display = "none";
  });
  window.addEventListener("keyup", (e) => keys.delete(e.code));
  let drag,
    dx = 0,
    dy = 0;
  canvas.onpointerdown = (e) => {
    canvas.setPointerCapture(e.pointerId);
    drag = e;
    tips.style.display = "none";
  };
  canvas.onpointermove = (e) => {
    if (drag?.pointerId !== e.pointerId) return;
    const speed = fov * 0.000052;
    yaw += (e.clientX - drag.clientX) * speed;
    pitch = clamp(pitch - (e.clientY - drag.clientY) * speed, -1.55, 1.5);
    drag = e;
  };
  canvas.onlostpointercapture = () => (drag = null);
  canvas.onwheel = (e) => {
    fov = clamp(fov + e.deltaY * 0.065, 20, 85);
  };
  const stick = $("stick"),
    knob = stick.firstElementChild;
  stick.onpointerdown = (e) => {
    stick.setPointerCapture(e.pointerId);
    stick.onpointermove(e);
  };
  stick.onpointermove = (e) => {
    if (!stick.hasPointerCapture(e.pointerId)) return;
    const r = stick.getBoundingClientRect();
    dx = (e.clientX - r.x - 56) / 36;
    dy = (r.y + 56 - e.clientY) / 36;
    const d = Math.max(1, Math.hypot(dx, dy));
    dx /= d;
    dy /= d;
    knob.style.transform = `translate(${36 * dx}px,${-36 * dy}px)`;
  };
  stick.onlostpointercapture = () => {
    dx = dy = 0;
    knob.style.transform = "";
  };
  window.addEventListener("blur", () => {
    keys.clear();
    drag = null;
    stick.onlostpointercapture();
  });
  const down = (...codes) => Number(codes.some((code) => keys.has(code)));
  return (dt) => {
    const f = dy + down("KeyW", "ArrowUp") - down("KeyS", "ArrowDown");
    const r = dx + down("KeyD", "ArrowRight") - down("KeyA", "ArrowLeft");
    const speed =
      (flying ? 24 : 3.7) * (down("ShiftLeft", "ShiftRight") ? 2.35 : 1);
    const step = (speed * dt) / Math.max(1, Math.hypot(f, r));
    const X = clamp(
      x + (f * Math.sin(yaw) + r * Math.cos(yaw)) * step,
      -310,
      308,
    );
    const Y = clamp(
      y + (f * Math.cos(yaw) - r * Math.sin(yaw)) * step,
      -155,
      227,
    );
    if (flying || clear(X + Math.sign(X - x) * 0.48, y)) x = X;
    if (flying || clear(x, Y + Math.sign(Y - y) * 0.48)) y = Y;
    if (flying)
      height = clamp(height + step * (down("KeyE") - down("KeyQ")), 48, 220);
    camera.position.set(x, height, -y);
    camera.rotation.set(pitch, -yaw, 0, "YXZ");
    camera.fov = MathUtils.damp(camera.fov, fov, 12, dt);
    camera.updateProjectionMatrix();
  };
}
