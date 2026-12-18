import { chromium } from "playwright-core";
import assert from "node:assert/strict";
const browser = await chromium.launch({
  channel: "chrome",
  args: ["--enable-unsafe-swiftshader"],
});
try {
  const page = await browser.newPage({
    viewport: { width: 1280, height: 760 },
  });
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  page.on("console", (m) => {
    if (m.type() === "error") errors.push(m.text());
  });
  page.on("response", (r) => {
    if (r.status() >= 400) errors.push(`${r.status()} ${r.url()}`);
  });
  await page.goto(process.argv[2] || "http://127.0.0.1:4180/", {
    waitUntil: "networkidle",
  });
  const frame = () =>
    page.evaluate(
      () =>
        new Promise((r) =>
          requestAnimationFrame(() => requestAnimationFrame(() => r())),
        ),
    );
  const capture = async (name) => {
    await frame();
    await page.screenshot({ path: `evidence/${name}.png` });
    assert.deepEqual(errors, []);
  };
  await page.locator("#loading").waitFor({ state: "hidden", timeout: 25000 });
  for (const [i, id] of ["scott", "rec", "curl"].entries()) {
    await page.selectOption("#places", { index: i });
    await capture(`${id}-entrance`);
    await page.keyboard.down("Shift");
    await page.keyboard.down("w");
    await page.waitForFunction(
      () => document.querySelector("#location").textContent !== "North Campus",
    );
    await page.keyboard.up("Shift");
    if (i > 0) {
      await page.waitForFunction(() =>
        document.querySelector("#target").textContent.endsWith("4 m"),
      );
      await page.keyboard.down("a");
    }
    await page.waitForSelector("#action:visible", { timeout: 12000 });
    await page.keyboard.up("w");
    if (i > 0) await page.keyboard.up("a");
    await capture(id);
    await page.keyboard.press("e");
    await page.locator("#action").waitFor({ state: "hidden" });
    await page.evaluate(async () => {
      const start = performance.now();
      for (let i = 0; i < 45 && performance.now() - start < 550; i++)
        await new Promise(requestAnimationFrame);
    });
    await capture(`${id}-item`);
    console.log(id, await page.innerText("#progress"));
    if (i > 0) {
      await page.waitForFunction(() =>
        document.querySelector("#target").textContent.startsWith("Exit"),
      );
      await page.keyboard.down("d");
      await page.waitForFunction(
        () => {
          const arrow = document.querySelector("#bearing");
          return new DOMMatrix(getComputedStyle(arrow).transform).b < 0.065;
        },
        null,
        { timeout: 9000 },
      );
      await page.keyboard.up("d");
      await frame();
      console.log(
        "Exit bearing",
        await page.locator("#bearing").evaluate((el) => el.style.transform),
      );
    }
    await page.keyboard.down("Shift");
    await page.keyboard.down("s");
    await page.waitForFunction(
      () => document.querySelector("#location").textContent === "North Campus",
      {},
      { timeout: 9000 },
    );
    await page.keyboard.up("s");
    await page.keyboard.up("Shift");
  }
  assert.equal(await page.innerText("#progress"), "Campus loop complete");
  await page.keyboard.press("f");
  await frame();
  assert.equal(await page.locator("#fly").innerText(), "Walk");
  await capture("air");
  await page.selectOption("#places", { index: 1 });
  assert.equal(await page.locator("#fly").innerText(), "Aerial");
  await frame();
  await page.setViewportSize({ width: 390, height: 844 });
  await page.click("#quality");
  assert.equal(await page.innerText("#quality"), "Performance");
  await capture("mobile");
  const touch = await browser.newPage({
    hasTouch: true,
    isMobile: true,
    viewport: { width: 390, height: 844 },
  });
  touch.on("pageerror", (e) => errors.push(e.message));
  await touch.goto(page.url());
  await touch.locator("#loading").waitFor({ state: "hidden" });
  const pad = await touch.locator("#stick").boundingBox();
  const input = await touch.context().newCDPSession(touch);
  await input.send("Input.dispatchTouchEvent", {
    type: "touchStart",
    touchPoints: [{ x: pad.x + 56, y: pad.y + 12 }],
  });
  await touch.waitForSelector("#action:visible");
  await input.send("Input.dispatchTouchEvent", {
    type: "touchEnd",
    touchPoints: [],
  });
  await touch.tap("#action");
  assert.equal(await touch.innerText("#progress"), "1 / 3 stops");
  await touch.screenshot({ path: "evidence/touch.png" });
  console.log("Touch walk and pickup passed");
  assert.deepEqual(errors, []);
} catch (error) {
  const page = browser.contexts()[0].pages()[0];
  console.error(await page.locator("body").innerText(), error.message);
  await page.screenshot({ path: "evidence/error.png" });
  throw error;
} finally {
  await browser.close();
}
