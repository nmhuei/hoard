const path = require('path');
const fs = require('fs');
const { chromium } = require('playwright');

const index = Number(process.argv[2]);
const outfile = process.argv[3];
if (!Number.isInteger(index) || !outfile) process.exit(2);

(async () => {
  fs.mkdirSync(path.dirname(path.resolve(outfile)), { recursive: true });
  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({ acceptDownloads: true });
  const page = await context.newPage();
  await page.goto('https://drive.proton.me/urls/00MNVW0SHG#do4wWWpAQ0Lw', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.locator('[data-testid="drive-explorer-row"]').nth(index).waitFor({ timeout: 60000 });
  const rows = await page.locator('[data-testid="drive-explorer-row"]').evaluateAll(rs => rs.map(r => r.innerText));
  console.log(JSON.stringify(rows, null, 2));
  const row = page.locator('[data-testid="drive-explorer-row"]').nth(index);
  const downloadPromise = page.waitForEvent('download', { timeout: 600000 }).catch(() => null);
  await row.locator('[data-testid="column-download"] button').click({ timeout: 10000 });
  let download = await downloadPromise;
  if (!download) {
    const promptPromise = page.waitForEvent('download', { timeout: 600000 }).catch(() => null);
    await page.locator('button:has-text("Download"), button:has-text("Scan & Download")').last().click({ timeout: 15000 });
    download = await promptPromise;
  }
  if (!download) throw new Error('no download');
  await download.saveAs(path.resolve(outfile));
  console.log(`saved row ${index} suggested=${download.suggestedFilename()} as ${outfile}`);
  await browser.close();
})();
