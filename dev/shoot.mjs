// Screenshots every slide of each story at 390×844, flags clipped or overlapping text,
// checks that the poster saves as a 1080×1920 PNG and that "all slides" saves one 1080-wide PNG per slide. Usage: node dev/shoot.mjs OUT_DIR page.html...
import { chromium } from "playwright";
import { mkdirSync, readdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { basename, resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [outDir, ...files] = process.argv.slice(2);
if (!outDir || !files.length) { console.error("usage: node dev/shoot.mjs OUT_DIR page.html..."); process.exit(2); }

async function launch() {
  try { return await chromium.launch(); }
  catch (e) { // no Playwright Chromium downloaded: use an installed browser
    for (const channel of ["chrome", "msedge"]) { try { return await chromium.launch({ channel }); } catch {} }
    throw e;
  }
}

// Runs in the page (reports element names only, never text: real exports go through here): text that is cut off, leaves the screen, or sits on other text on the visible slide.
function findProblems() {
  const slide = document.querySelector("#issue > section.on");
  const W = innerWidth, H = innerHeight, out = [];
  const label = el => el.tagName.toLowerCase() + (el.className && typeof el.className === "string" ? "." + el.className.trim().split(/\s+/).join(".") : "");
  const visible = el => { const s = getComputedStyle(el); return s.visibility !== "hidden" && s.display !== "none" && +s.opacity > 0 && !el.closest("[hidden]"); };
  for (const el of slide.querySelectorAll("*")) {
    if (!visible(el) || el.closest(".sr")) continue;
    const s = getComputedStyle(el);
    // .clamp is the template's deliberate ellipsis for text too long even at its floor size
    if (s.overflow !== "visible" && !el.classList.contains("clamp") && el.textContent.trim() && (el.scrollWidth > el.clientWidth + 1 || el.scrollHeight > el.clientHeight + 1))
      out.push(`clipped ${label(el)} (${el.scrollWidth}×${el.scrollHeight} in ${el.clientWidth}×${el.clientHeight})`);
  }
  const boxes = [];
  const walk = document.createTreeWalker(slide, NodeFilter.SHOW_TEXT);
  for (let n; (n = walk.nextNode());) {
    const el = n.parentElement;
    if (!n.data.trim() || !visible(el) || el.closest(".sr")) continue;
    const r = document.createRange(); r.selectNodeContents(n);
    for (const b of r.getClientRects()) {
      if (b.width < 1) continue;
      if (b.left < -1 || b.right > W + 1 || b.top < -1 || b.bottom > H + 1)
        out.push(`off-screen ${label(el)}`);
      boxes.push({ b, el });
    }
  }
  for (let i = 0; i < boxes.length; i++) for (let j = i + 1; j < boxes.length; j++) {
    const A = boxes[i], B = boxes[j];
    if (A.el.contains(B.el) || B.el.contains(A.el)) continue; // lines of one element, or inline runs inside it
    // a text box spans the font's full ascent and descent; trim it to roughly the ink
    const ink = b => ({ l: b.left, r: b.right, t: b.top + 0.2 * b.height, btm: b.bottom - 0.2 * b.height });
    const a = ink(A.b), c = ink(B.b);
    if (Math.min(a.r, c.r) - Math.max(a.l, c.l) > 2 && Math.min(a.btm, c.btm) - Math.max(a.t, c.t) > 2)
      out.push(`overlap ${label(A.el)} × ${label(B.el)}`);
  }
  return [...new Set(out)];
}

const browser = await launch();
let failures = 0;
for (const file of files) {
  const name = basename(file, ".html"), dir = resolve(outDir, name);
  mkdirSync(dir, { recursive: true });
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, acceptDownloads: true });
  const page = await ctx.newPage();
  const errors = [];
  page.on("pageerror", e => errors.push(e.message));
  await page.goto(pathToFileURL(resolve(file)).href + "#p=1&still");
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(400); // fitAll runs after fonts load
  const total = await page.locator("#issue > section.page").count();
  const report = [];
  for (let i = 1; i <= total; i++) {
    if (i > 1) { await page.keyboard.press("ArrowRight"); await page.waitForTimeout(120); }
    const key = String(i).padStart(2, "0");
    await page.screenshot({ path: `${dir}/${key}.png` });
    const problems = await page.evaluate(findProblems);
    problems.forEach(p => report.push(`slide ${i}: ${p}`));
  }
  // the last slide is the poster: save it and read the PNG size from its IHDR chunk
  const [download] = await Promise.all([page.waitForEvent("download"), page.locator(".acts button").first().click()]);
  const png = `${dir}/poster.png`;
  await download.saveAs(png);
  const buf = readFileSync(png);
  const w = buf.readUInt32BE(16), h = buf.readUInt32BE(20);
  if (buf.toString("latin1", 1, 4) !== "PNG" || w !== 1080 || h !== 1920) report.push(`poster: expected 1080×1920 PNG, got ${w}×${h}`);
  // "all slides": one PNG per slide, 1080 wide, into export/ (needs the CDN once for modern-screenshot)
  rmSync(`${dir}/export`, { recursive: true, force: true }); mkdirSync(`${dir}/export`);
  const saved = [];
  const onDownload = d => saved.push(d.saveAs(`${dir}/export/${d.suggestedFilename()}`));
  page.on("download", onDownload);
  await page.locator(".acts button.ghost:visible").click();
  await page.waitForFunction(() => !document.querySelector(".acts button.ghost:not([hidden])").disabled, null, { timeout: 120000 });
  await page.waitForTimeout(500);
  page.off("download", onDownload);
  await Promise.all(saved);
  if (saved.length !== total) report.push(`all slides: expected ${total} PNGs, got ${saved.length}`);
  for (const f of readdirSync(`${dir}/export`)) {
    const b = readFileSync(`${dir}/export/${f}`);
    if (b.toString("latin1", 1, 4) !== "PNG" || b.readUInt32BE(16) !== 1080) report.push(`all slides: ${f} is not a 1080-wide PNG`);
  }
  if (await page.locator("#issue.exporting").count()) report.push("all slides: page stuck in export mode");
  errors.forEach(e => report.push(`js error: ${e}`));
  // one contact sheet per page, to review every slide at a glance
  const imgs = [...Array(total).keys()].map(i => readFileSync(`${dir}/${String(i + 1).padStart(2, "0")}.png`).toString("base64"));
  await page.setViewportSize({ width: 390 * 5 + 60, height: 844 });
  await page.setContent(`<body style="margin:0;background:#555;display:grid;grid-template-columns:repeat(5,390px);gap:10px;padding:10px">${
    imgs.map(b => `<img style="width:390px" src="data:image/png;base64,${b}">`).join("")}</body>`);
  await page.screenshot({ path: `${dir}/sheet.png`, fullPage: true, scale: "css" });
  writeFileSync(`${dir}/report.txt`, report.join("\n") + "\n");
  console.log(`${name}: ${total} slides, poster ${w}×${h}, ${report.length ? report.length + " problem(s)" : "ok"} -> ${dir}`);
  report.forEach(r => console.log("  " + r));
  failures += report.length;
  await ctx.close();
}
await browser.close();
process.exit(failures ? 1 : 0);
