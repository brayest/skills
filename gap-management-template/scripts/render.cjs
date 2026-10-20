#!/usr/bin/env node
// Render an HTML file to PDF (document) or PNG (diagram) with headless Chrome via puppeteer.
// Usage: node render.cjs pdf <in.html> <out.pdf>
//        node render.cjs png <in.html> <out.png>   (captures the .canvas element at 2x)
const fs = require('fs'), path = require('path'), os = require('os'), { pathToFileURL } = require('url');

function loadPuppeteer() {
  const tried = [];
  for (const c of [process.env.PUPPETEER_MODULE, 'puppeteer-core', 'puppeteer'].filter(Boolean)) {
    try { return require(c); } catch (e) { tried.push(c); }
  }
  const npx = path.join(os.homedir(), '.npm', '_npx');
  if (fs.existsSync(npx)) {
    for (const d of fs.readdirSync(npx)) {
      for (const mod of ['puppeteer-core', 'puppeteer']) {
        const p = path.join(npx, d, 'node_modules', mod);
        if (fs.existsSync(p)) { try { return require(p); } catch (e) { tried.push(p); } }
      }
    }
  }
  throw new Error(`puppeteer not found (tried: ${tried.join(', ')}). ` +
    'Set PUPPETEER_MODULE=/abs/path/to/node_modules/puppeteer or run `npm i puppeteer-core` in the kit.');
}

function chromePath() {
  const cands = [process.env.CHROME_PATH,
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/usr/bin/google-chrome', '/usr/bin/chromium'].filter(Boolean);
  for (const c of cands) if (fs.existsSync(c)) return c;
  throw new Error('Chrome not found. Set CHROME_PATH to a Chrome/Chromium executable.');
}

(async () => {
  const [mode, inFile, outFile] = process.argv.slice(2);
  if (!['pdf', 'png'].includes(mode) || !inFile || !outFile) {
    throw new Error('usage: render.cjs pdf|png <in.html> <out>');
  }
  const puppeteer = loadPuppeteer();
  const browser = await puppeteer.launch({ executablePath: chromePath(), headless: true, args: ['--allow-file-access-from-files'] });
  try {
    const page = await browser.newPage();
    if (mode === 'png') await page.setViewport({ width: 1700, height: 1000, deviceScaleFactor: 2 });
    await page.goto(pathToFileURL(path.resolve(inFile)).href, { waitUntil: 'networkidle0' });
    await page.evaluate(async () => { await document.fonts.ready; });
    const broken = await page.evaluate(() => [...document.images].filter(i => !i.complete || i.naturalWidth === 0).map(i => i.src));
    if (broken.length) throw new Error('broken images: ' + broken.join(', '));
    if (mode === 'pdf') {
      await page.pdf({ path: outFile, preferCSSPageSize: true, printBackground: true });
    } else {
      const el = await page.$('.canvas');
      if (!el) throw new Error('no .canvas element in ' + inFile);
      await el.screenshot({ path: outFile });
    }
    console.log(`rendered ${mode}: ${outFile}`);
  } finally { await browser.close(); }
})().catch(e => { console.error(e.message || e); process.exit(1); });
