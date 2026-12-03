// Builds docs/demo.jpg for the README from the synthetic example's screenshots (run dev/shoot.mjs first).
// Usage: node dev/demo.mjs SHOTS_DIR OUT.jpg
import { chromium } from "playwright";
import { readFileSync } from "node:fs";

const [dir, out] = process.argv.slice(2);
const pick = ["01.png", "04.png", "05.png", "09.png", "poster.png"]; // cover, minutes, topics, rhythm, the saved PNG (9:16, so 475px wide)
const src = f => "data:image/png;base64," + readFileSync(`${dir}/${f}`).toString("base64");
const browser = await chromium.launch().catch(() => chromium.launch({ channel: "chrome" }));
const page = await browser.newPage({ viewport: { width: 4 * 390 + 475 + 6 * 24, height: 844 + 48 } });
await page.setContent(`<body style="margin:0;background:#0b0b0b;display:flex;gap:24px;padding:24px">${
  pick.map(f => `<img src="${src(f)}" style="height:844px;border-radius:24px">`).join("")}</body>`);
await page.screenshot({ path: out, quality: 85 }); // JPEG: grain and auras make PNG ~1 MB
await browser.close();
console.log("demo -> " + out);
