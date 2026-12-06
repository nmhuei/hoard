const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const label = process.argv[2];
const outfile = process.argv[3];
if (!label || !outfile) {
  console.error('usage: node proton_download_one.js <row-label> <outfile>');
  process.exit(2);
}

(async () => {
  const outdir = path.dirname(path.resolve(outfile));
  fs.mkdirSync(outdir, { recursive: true });
  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({ acceptDownloads: true });
  const page = await context.newPage();
  await page.goto('https://drive.proton.me/urls/00MNVW0SHG#do4wWWpAQ0Lw', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.locator('[data-testid="drive-explorer-row"]').first().waitFor({ timeout: 60000 });
  const row = page.locator('[data-testid="drive-explorer-row"]', { hasText: label }).first();
  await row.waitFor({ timeout: 30000 });
  await row.scrollIntoViewIfNeeded();

  let downloadPromise = page.waitForEvent('download', { timeout: 120000 }).catch(() => null);
  await row.locator('[data-testid="column-download"] button').first().click({ timeout: 10000 });
  let download = await downloadPromise;
  if (!download) {
    downloadPromise = page.waitForEvent('download', { timeout: 120000 }).catch(() => null);
    const prompt = page.locator('button:has-text("Download"), button:has-text("Scan & Download")').last();
    await prompt.click({ timeout: 15000 });
    download = await downloadPromise;
  }
  if (!download) throw new Error(`No download for ${label}`);
  await download.saveAs(path.resolve(outfile));
  console.log(`saved ${label} suggested=${download.suggestedFilename()} as ${outfile}`);
  await browser.close();
})();
