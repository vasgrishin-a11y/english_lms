// Run with: node --test lms/tests/js/raccoon_scene.test.js
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const path = require("node:path");

const script = fs.readFileSync(path.join(__dirname, "../../static/lms/js/raccoon_scene.js"), "utf8");

async function render(season, time, reduced = false) {
  const strokes = [];
  const scales = [];
  const ctx = new Proxy({}, {
    get(target, key) {
      if (key in target) return target[key];
      if (key === "createLinearGradient" || key === "createRadialGradient") {
        return () => ({ addColorStop() {} });
      }
      if (key === "stroke") return () => strokes.push(target.strokeStyle);
      if (key === "scale") return (x, y) => scales.push([x, y]);
      return () => {};
    }
  });
  const canvas = { getContext: () => ctx };
  const attrs = { "data-season": season, "data-pet-src": "face", "data-sleep-src": "sleep", "data-books-src": "books" };
  const root = {
    clientWidth: 640, clientHeight: 56,
    querySelector: () => canvas,
    getAttribute: key => attrs[key],
    setAttribute: (key, value) => { attrs[key] = value; }
  };
  let timer;
  const raf = callback => { callback(time); return 1; };
  const window = {
    location: { search: "" }, devicePixelRatio: 1,
    matchMedia: () => ({ matches: reduced }),
    setTimeout: callback => { timer = callback; return 1; },
    clearTimeout() {}, cancelAnimationFrame() {}, addEventListener() {},
    requestAnimationFrame: raf
  };
  const document = {
    readyState: "complete", hidden: false,
    querySelector: () => root, addEventListener() {}
  };
  class Image {
    set src(value) { this.onload(); }
  }
  vm.runInNewContext(script, { window, document, Image, performance: { now: () => 0 }, requestAnimationFrame: raf });
  await new Promise(resolve => setImmediate(resolve));
  if (timer) timer();
  return { strokes, scales, attrs };
}

test("winter skates appear on the ice in both directions, but not on land", async () => {
  const outward = await render("winter", 56000 * 0.34);
  const homeward = await render("winter", 56000 * 0.74);
  const walking = await render("winter", 56000 * 0.15);
  assert.equal(outward.strokes.filter(color => color === "#526f82").length, 2);
  assert.equal(homeward.strokes.filter(color => color === "#526f82").length, 2);
  assert(outward.scales.some(([x, y]) => x > 1 && x === y));
  assert(homeward.scales.some(([x, y]) => x < -1 && x === -y));
  assert(!walking.strokes.includes("#526f82"));
  assert.match(outward.attrs["aria-label"], /коньках/);
});

test("other seasons and reduced motion do not show skating", async () => {
  const summer = await render("summer", 56000 * 0.34);
  const reduced = await render("winter", 56000 * 0.34, true);
  assert(!summer.strokes.includes("#526f82"));
  assert(!reduced.strokes.includes("#526f82"));
});
