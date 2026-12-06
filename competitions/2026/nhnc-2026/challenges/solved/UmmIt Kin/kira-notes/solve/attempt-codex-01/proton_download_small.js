const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const out = path.join(__dirname, 'proton_files');
fs.mkdirSync(out, { recursive: true });

async function clickDownloadInRow(page, label) {
  console.log(`TARGET ${label}`);
  const row = page.locator('[data-testid="drive-explorer-row"]', { hasText: label }).first();
  await row.waitFor({ timeout: 60000 });
  await row.scrollIntoViewIfNeeded();
  const button = row.locator('[data-testid="column-download"] button, button:has-text("Download")').first();
  await button.click({ timeout: 10000 });
  await page.waitForTimeout(2000);

  let downloadPromise = page.waitForEvent('download', { timeout: 120000 }).catch(() => null);
  const modalDownload = page.locator('button:has-text("Download"), button:has-text("Scan & Download")').last();
  if (await modalDownload.count()) {
    await modalDownload.click({ timeout: 10000 }).catch(() => {});
  }
  let download = await downloadPromise;
  if (!download) {
    downloadPromise = page.waitForEvent('download', { timeout: 120000 }).catch(() => null);
    await page.locator('button:has-text("Scan & Download")').last().click({ timeout: 10000 }).catch(() => {});
    download = await downloadPromise;
  }
  if (!download) throw new Error(`No download for ${label}`);
  const suggested = download.suggestedFilename().replace(/[/\\]/g, '_');
  const target = path.join(out, suggested);
  await download.saveAs(target);
  console.log(`DOWNLOADED ${target}`);
}

(async () => {
  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({ acceptDownloads: true });
  const page = await context.newPage();
  page.on('console', msg => fs.appendFileSync(path.join(out, 'console.log'), `${msg.type()} ${msg.text()}\n`));
  page.on('response', async resp => {
    const url = resp.url();
    if (/drive.*(revisions|blocks|download|urls|volumes|files)/i.test(url)) {
      fs.appendFileSync(path.join(out, 'responses.log'), `${resp.status()} ${url}\n`);
    }
  });
  await page.goto('https://drive.proton.me/urls/00MNVW0SHG#do4wWWpAQ0Lw', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.locator('[data-testid="drive-explorer-row"]').first().waitFor({ timeout: 60000 });
  await page.screenshot({ path: path.join(out, 'loaded.png'), fullPage: true });

  for (const label of ['Some Backup 01.png', 'noth']) {
    await clickDownloadInRow(page, label);
    await page.waitForTimeout(2000);
  }
  await browser.close();
})();
