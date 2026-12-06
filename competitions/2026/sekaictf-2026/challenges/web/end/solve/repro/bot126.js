// Faithful mirror of the challenge bot (puppeteer 22.12 -> Chromium 126)
const puppeteer = require('puppeteer')
const TOKEN = 'REPRO_ADMIN_TOKEN_123'
const URL = process.env.TARGET || 'http://127.0.0.1:4000/view/expl/start'
const WAIT = parseInt(process.env.WAIT || '15000', 10)
const sleep = ms => new Promise(r => setTimeout(r, ms))
;(async () => {
  const browser = await puppeteer.launch({
    headless: 'new',
    args: [
      '--no-sandbox',
      '--js-flags=--jitless,--no-expose-wasm',
      '--disable-gpu', '--disable-dev-shm-usage',
      '--unsafely-treat-insecure-origin-as-secure=http://127.0.0.1:4000,http://127.0.0.1:4555',
    ],
  })
  const v = await browser.version()
  console.log('CHROME', v)
  const page = await browser.newPage()
  page.on('console', m => console.log('[console]', m.type(), m.text()))
  page.on('pageerror', e => console.log('[pageerror]', e.message))
  await page.setCookie({ name: 'session', value: TOKEN, domain: '127.0.0.1', path: '/', httpOnly: true, sameSite: 'Lax' })
  try { await Promise.race([page.goto(URL, { waitUntil: 'networkidle0' }), sleep(15000)]) } catch (e) { console.log('goto', e.message) }
  await sleep(WAIT)
  await browser.close()
})()
