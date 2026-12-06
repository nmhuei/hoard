// Runs inside ghcr.io/puppeteer/puppeteer:22.12.0 (Chromium 126). Mirrors the challenge bot.
const puppeteer = require('puppeteer')
const TOKEN = 'REPRO_ADMIN_TOKEN_123'
const HOST = process.env.PROXYHOST || 'host.docker.internal'
const URL = `http://${HOST}:4000/view/expl/start`
const sleep = ms => new Promise(r => setTimeout(r, ms))
;(async () => {
  const browser = await puppeteer.launch({
    headless: 'new',
    args: ['--no-sandbox', '--js-flags=--jitless,--no-expose-wasm', '--disable-gpu', '--disable-dev-shm-usage',
      `--unsafely-treat-insecure-origin-as-secure=http://${HOST}:4000,http://${HOST}:4555`],
  })
  console.log('CHROME', await browser.version())
  const page = await browser.newPage()
  page.on('console', m => console.log('[console]', m.type(), m.text()))
  page.on('pageerror', e => console.log('[pageerror]', e.message))
  await page.setCookie({ name: 'session', value: TOKEN, domain: HOST, path: '/', httpOnly: true, sameSite: 'Lax' })
  try { await Promise.race([page.goto(URL, { waitUntil: 'networkidle0' }), sleep(15000)]) } catch (e) { console.log('goto', e.message) }
  await sleep(12000)
  await browser.close()
})()
