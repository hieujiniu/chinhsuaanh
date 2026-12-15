// node scripts/render.js <file.html-không-đuôi>
const { chromium } = require('playwright');
(async () => {
  const out = process.argv[2];
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 2 });
  await pg.goto('file://' + out + '.html'); await pg.waitForTimeout(300);
  await pg.pdf({ path: out + '.pdf', format: 'A4', printBackground: true });
  await pg.locator('.page').screenshot({ path: out + '.png' });
  await b.close();
})();
