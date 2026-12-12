// Renders each slide in instagram.html to instagram/slide_N.png at 1080x1350.
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const out = path.join(__dirname, 'instagram');
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 } });
  await page.goto('file://' + path.join(__dirname, 'instagram.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(500);
  for (const [i, el] of (await page.$$('.slide')).entries()) {
    await el.screenshot({ path: path.join(out, `slide_${i + 1}.png`) });
  }
  await browser.close();
})();
