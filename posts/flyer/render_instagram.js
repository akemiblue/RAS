// Renders each .slide in an HTML file to PNGs at the slide's own size.
// Usage: node render_instagram.js [instagram.html] [instagram] [1080] [1350]
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const [src = 'instagram.html', dir = 'instagram', w = '1080', h = '1350'] = process.argv.slice(2);
  const out = path.join(__dirname, dir);
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: +w, height: +h } });
  await page.goto('file://' + path.join(__dirname, src));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(500);
  for (const [i, el] of (await page.$$('.slide')).entries()) {
    await el.screenshot({ path: path.join(out, `slide_${i + 1}.png`) });
  }
  await browser.close();
})();
