const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const out = path.join(__dirname, 'proton_browser');
fs.mkdirSync(out, { recursive: true });

(async () => {
  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({ acceptDownloads: true });
  const page = await context.newPage();

  page.on('console', msg => fs.appendFileSync(path.join(out, 'console.log'), `${msg.type()} ${msg.text()}\n`));
  page.on('response', async resp => {
    const url = resp.url();
    if (!/drive-api\.proton\.me|151\.158|Kira|urls\//i.test(url)) return;
    let body = '';
    try {
      const ct = resp.headers()['content-type'] || '';
      if (/json|text|html/.test(ct)) body = (await resp.text()).slice(0, 5000);
    } catch {}
    fs.appendFileSync(path.join(out, 'responses.log'), `\n=== ${resp.status()} ${url}\n${body}\n`);
  });

  const url = 'https://drive.proton.me/urls/00MNVW0SHG#do4wWWpAQ0Lw';
  await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.waitForTimeout(15000);
  await page.screenshot({ path: path.join(out, 'initial.png'), fullPage: true });
  fs.writeFileSync(path.join(out, 'initial.html'), await page.content());

  const dump = async (label) => {
    const text = await page.locator('body').innerText({ timeout: 5000 }).catch(e => `ERR ${e.message}`);
    fs.writeFileSync(path.join(out, `${label}.txt`), text);
    console.log(`--- ${label} ---\n${text.slice(0, 4000)}`);
  };
  await dump('body_initial');

  const candidates = [
    'button:has-text("Download")',
    '[data-testid*="download"]',
    'text=/download/i',
    'button:has-text("Save")',
    'button:has-text("Preview")',
  ];

  for (const sel of candidates) {
    const loc = page.locator(sel).first();
    const count = await page.locator(sel).count().catch(() => 0);
    console.log(`selector ${sel} count=${count}`);
    if (!count) continue;
    try {
      const downloadPromise = page.waitForEvent('download', { timeout: 30000 }).catch(() => null);
      await loc.click({ timeout: 10000 });
      const download = await downloadPromise;
      await page.waitForTimeout(5000);
      if (download) {
        const suggested = download.suggestedFilename();
        const target = path.join(out, suggested);
        await download.saveAs(target);
        console.log(`DOWNLOADED ${target}`);
        break;
      }
      await page.screenshot({ path: path.join(out, `after_${sel.replace(/[^a-z0-9]+/gi, '_')}.png`), fullPage: true });
      await dump(`after_${sel.replace(/[^a-z0-9]+/gi, '_')}`);
    } catch (e) {
      console.log(`click failed ${sel}: ${e.message}`);
    }
  }

  fs.writeFileSync(path.join(out, 'final.html'), await page.content());
  await page.screenshot({ path: path.join(out, 'final.png'), fullPage: true });
  await browser.close();
})();
