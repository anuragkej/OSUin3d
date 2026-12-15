import { chromium } from "playwright-core";
import assert from "node:assert/strict";
const browser = await chromium.launch({
  channel: "chrome",
  args: ["--enable-unsafe-swiftshader"],
});
try {
  const page = await browser.newPage({ viewport: { width: 950, height: 570 } });
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  page.on("console", (m) => {
    if (m.type() === "error") errors.push(m.text());
  });
  await page.goto(process.argv[2] || "http://127.0.0.1:4173/", {
    waitUntil: "networkidle",
  });
  const frame = () =>
    page.evaluate(
      () =>
        new Promise((r) =>
          requestAnimationFrame(() => requestAnimationFrame(() => r())),
        ),
    );
  await frame();
  console.log(errors);
  assert.deepEqual(errors, []);
  await page.screenshot({ path: "walk.png" });
  await page.keyboard.down("w");
  await frame();
  await page.keyboard.up("w");
  await page.keyboard.press("f");
  await frame();
  assert.equal(await page.locator("#fly").innerText(), "Walk");
  await page.screenshot({ path: "air.png" });
  await page.selectOption("#places", { index: 1 });
  assert.equal(await page.locator("#fly").innerText(), "Aerial");
  await frame();
  await page.screenshot({ path: "tower.png" });
  assert.deepEqual(errors, []);
} finally {
  await browser.close();
}
