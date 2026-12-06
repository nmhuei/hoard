const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage();
  await page.goto('http://challenges.ringzer0ctf.com:10191/', { waitUntil: 'networkidle' });
  const tests = ['%17%0a', '%2517%250a', 'test'];
  for (const value of tests) {
    await page.fill('input[name=opcode]', value);
    await page.click('input[type=submit]');
    await page.waitForLoadState('networkidle');
    const text = await page.locator('body').innerText();
    console.log(`\\n==== ${value} len=${text.length} ====`);
    console.log(text.slice(-2000));
  }
  await browser.close();
})();
