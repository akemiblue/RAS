// Renders flyer.html to flyer.png (approx. 350dpi) and flyer.pdf (A4, for printing).
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 3.7 });
  await page.goto('file://' + path.join(__dirname, process.argv[2] || 'flyer.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(500);
  await page.screenshot({ path: path.join(__dirname, (process.argv[3] || 'flyer') + '.png') });
  await page.pdf({ path: path.join(__dirname, (process.argv[3] || 'flyer') + '.pdf'), format: 'A4', printBackground: true });
  await browser.close();
})();
