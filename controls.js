import { MathUtils } from "three";
import { local } from "./physics.js";

const stops = {
  scott: ["Greens & Grains", "Pick up a bowl"],
  rec: ["Rec Sports", "Check in"],
  curl: ["Pickup A", "Collect order 143"],
};
const $ = (id) => document.getElementById(id);
const clamp = MathUtils.clamp;

export function controls(camera, canvas, game, take) {
  const locations = [
    ...game.doors.map((v) => [
      v.name,
      v.x + Math.sin(v.angle) * 9,
      v.y - Math.cos(v.angle) * 9,
      -v.angle,
      0.08,
    ]),
    ["Davis Tower", 7, 78, -0.1, 0.31],
    ["Oak Walk", 51, 115, 1.62, 0.08],
    ["Woodruff Avenue", 14, -16, 0.02, 0.1],
  ];
  const earned = new Set();
  const action = $("action");
  let active = null,
    vx = 0,
    vy = 0,
    vz = 0,
    lift = 0,
    stride = 0;
  function interact() {
    if (!active) return;
    take(active.id);
    earned.add(active.id);
    places.options[game.doors.indexOf(active)].text = `✓ ${active.name}`;
    $("progress").textContent =
      earned.size === game.doors.length
        ? "Campus loop complete"
        : `${earned.size} / ${game.doors.length} stops`;
    active = null;
    action.hidden = true;
    canvas.focus();
  }
  action.onclick = interact;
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
      [x, y] = ground;
      vx = vy = lift = vz = 0;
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
      ? "Move with the pad. Drag to look around. Follow the arrow and tap the action when it appears."
      : "Double-click for mouse look · Esc release · Shift run · Space jump · E interact · F aerial · Q/E altitude";
    tips.style.display = tips.style.display === "block" ? "none" : "block";
  };
  window.addEventListener("keydown", (e) => {
    if (e.target === places || e.metaKey || e.ctrlKey) return;
    if (!e.repeat && e.code === "KeyF") mode(!flying);
    if (!flying && !e.repeat && e.code === "KeyE") interact();
    if (!flying && e.code === "Space") {
      e.preventDefault();
      if (!e.repeat && lift === 0) vz = 3.35;
    }
    keys.add(e.code);
    if (keys.size) tips.style.display = "none";
  });
  window.addEventListener("keyup", (e) => keys.delete(e.code));
  let drag,
    dx = 0,
    dy = 0;
  canvas.ondblclick = () => {
    if (matchMedia("(pointer:fine)").matches && canvas.requestPointerLock)
      canvas.requestPointerLock()?.catch(() => {
        tips.style.display = "block";
      });
  };
  document.addEventListener("mousemove", (e) => {
    if (document.pointerLockElement !== canvas) return;
    yaw += e.movementX * fov * 0.00004;
    pitch = clamp(pitch - e.movementY * fov * 0.00004, -1.55, 1.5);
  });
  canvas.onpointerdown = (e) => {
    if (document.pointerLockElement === canvas) {
      interact();
      return;
    }
    canvas.setPointerCapture(e.pointerId);
    drag = e;
    tips.style.display = "none";
  };
  canvas.onpointermove = (e) => {
    if (
      document.pointerLockElement === canvas ||
      drag?.pointerId !== e.pointerId
    )
      return;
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
  function guide() {
    const room = game.doors.find((v) => {
      const p = local({ x, y }, v);
      return !flying && p.y > 0 && p.y < v.depth && Math.abs(p.x) < v.width / 2;
    });
    const goal =
      room ??
      game.doors
        .filter((v) => !earned.has(v.id))
        .sort(
          (a, b) => Math.hypot(a.x - x, a.y - y) - Math.hypot(b.x - x, b.y - y),
        )[0];
    $("location").textContent = room?.name ?? "North Campus";
    action.hidden = true;
    active = null;
    if (!goal) {
      $("target").textContent = "All stops visited";
      return;
    }
    const [name, verb] = stops[goal.id];
    const [u, v] = goal.pickup;
    const c = Math.cos(goal.angle),
      s = Math.sin(goal.angle);
    const returning = room && earned.has(room.id);
    const approach = room && !returning;
    const X = goal.x - x + (approach ? c * u - s * v : 0),
      Y = goal.y - y + (approach ? s * u + c * v : 0);
    const dist = Math.hypot(X, Y);
    $("bearing").style.transform = `rotate(${Math.atan2(X, Y) - yaw}rad)`;
    const label = returning ? "Exit" : room ? name : goal.name;
    $("target").textContent = `${label} · ${Math.round(dist)} m`;
    if (room && !earned.has(room.id) && dist < 2.1) {
      active = room;
      action.textContent = `E · ${verb}`;
      action.hidden = false;
    }
  }
  return (dt) => {
    const f = dy + down("KeyW", "ArrowUp") - down("KeyS", "ArrowDown");
    const r = dx + down("KeyD", "ArrowRight") - down("KeyA", "ArrowLeft");
    const speed =
      (flying ? 24 : down("ShiftLeft", "ShiftRight") ? 5.9 : 2.65) /
      Math.max(1, Math.hypot(f, r));
    vx = MathUtils.damp(
      vx,
      (f * Math.sin(yaw) + r * Math.cos(yaw)) * speed,
      14,
      dt,
    );
    vy = MathUtils.damp(
      vy,
      (f * Math.cos(yaw) - r * Math.sin(yaw)) * speed,
      14,
      dt,
    );
    if (flying) {
      x = clamp(x + vx * dt, -310, 308);
      y = clamp(y + vy * dt, -155, 227);
      height = clamp(height + dt * 24 * (down("KeyE") - down("KeyQ")), 48, 220);
    } else {
      const p = { x, y };
      game.move(p, vx, vy, dt);
      const travel = Math.hypot(p.x - x, p.y - y);
      stride += travel * 4.8;
      x = p.x;
      y = p.y;
      lift = Math.max(0, lift + vz * dt - 4.905 * dt * dt);
      vz = lift === 0 ? 0 : vz - 9.81 * dt;
      height = 1.67 + lift + Math.sin(stride) * Math.min(0.025, travel * 0.1);
    }
    guide();
    camera.position.set(x, height, -y);
    camera.rotation.set(pitch, -yaw, 0, "YXZ");
    camera.fov = MathUtils.damp(camera.fov, fov, 12, dt);
    camera.updateProjectionMatrix();
  };
}
