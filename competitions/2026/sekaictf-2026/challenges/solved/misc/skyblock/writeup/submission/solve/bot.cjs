// Skyblock solver bot — mineflayer via ViaProxy (offline) -> server proto 775
const mineflayer = require('mineflayer');

const HOST = process.env.MC_HOST || '127.0.0.1';
const PORT = parseInt(process.env.MC_PORT || '25568', 10);
const USER = process.env.MC_USER || 'MossyQuartz';
const PW   = process.env.MC_PW   || ('SkyPw_' + (process.env.MC_USER || 'MossyQuartz') + '_2026');
const VER  = process.env.MC_VER  || '1.21.11';

const log = (...a) => console.log(new Date().toISOString().slice(11,23), ...a);

log('CONNECT', {HOST, PORT, USER, VER});

const bot = mineflayer.createBot({
  host: HOST, port: PORT, username: USER, auth: 'offline',
  version: VER, checkTimeoutInterval: 60000, hideErrors: false,
});

function describeItem(it) {
  if (!it) return null;
  let lore = [];
  try {
    const c = it.components || [];
    // prismarine-item 1.21+: components array
  } catch (e) {}
  let cl = null;
  try { cl = it.customLore; } catch (e) {}
  return {
    slot: it.slot, name: it.name, count: it.count,
    displayName: it.customName || it.displayName,
    lore: it.customLore || null,
    nbt: it.nbt ? JSON.stringify(it.nbt).slice(0, 600) : null,
  };
}

function dumpWindow(win, tag) {
  log('=== WINDOW', tag, 'id=' + win.id, 'type=' + win.type, 'title=' + JSON.stringify(win.title), 'slots=' + win.slots.length, '===');
  win.slots.forEach((it, i) => {
    if (!it) return;
    log('  SLOT', i, '|', it.name, 'x' + it.count, '| name=' + JSON.stringify(it.customName || it.displayName), '| lore=' + JSON.stringify(it.customLore));
    if (it.nbt) log('      NBT', JSON.stringify(it.nbt).slice(0, 1500));
  });
}

bot.on('windowOpen', (win) => { dumpWindow(win, 'OPEN'); });

bot.on('message', (jsonMsg, position) => {
  try { log('CHAT[' + position + ']', jsonMsg.toString()); }
  catch (e) { log('CHAT?', JSON.stringify(jsonMsg).slice(0,500)); }
});

// ---- Dialog (AuthMe prejoin register/login) responder ----
const nbt = require('prismarine-nbt');
let dialogHandled = false;

// Build a nameless network NBT compound of string entries: 0x0a {0x08 len name len val} ... 0x00
function nbtStringCompound(obj) {
  const parts = [Buffer.from([0x0a])];
  for (const [k, v] of Object.entries(obj)) {
    const kb = Buffer.from(k, 'utf8'), vb = Buffer.from(v, 'utf8');
    const kh = Buffer.alloc(3); kh[0] = 0x08; kh.writeUInt16BE(kb.length, 1);
    const vl = Buffer.alloc(2); vl.writeUInt16BE(vb.length, 0);
    parts.push(kh, kb, vl, vb);
  }
  parts.push(Buffer.from([0x00]));
  return Buffer.concat(parts);
}
bot._client.on('packet', (data, meta) => {
  if (meta.name === 'clear_dialog') { dialogHandled = false; return; }
  if (meta.name !== 'show_dialog') return;
  try {
    const dlg = nbt.simplify(data.dialog);
    const inputs = (dlg.inputs || []).map(i => i.key);
    const actions = dlg.actions || [];
    // pick the submit action (id ending in /submit), else first dynamic/custom action
    let act = actions.find(a => a.action && /\/submit$/.test(a.action.id || '')) ||
              actions.find(a => a.action && a.action.type === 'minecraft:dynamic/custom');
    const id = act && act.action && act.action.id;
    log('DIALOG title=' + JSON.stringify(dlg.title && dlg.title.text) + ' inputs=' + JSON.stringify(inputs) + ' submitId=' + id);
    if (!id) { log('DIALOG: no submit action found'); return; }
    if (dialogHandled) { log('DIALOG already handled, skip'); return; }
    dialogHandled = true;
    const value = {};
    for (const k of inputs) value[k] = PW;
    // optionalTagCodec: present => nameless tag bytes; absent => single 0x00. Then varint length-prefixed by protocol type.
    const payload = inputs.length ? nbtStringCompound(value) : Buffer.from([0x00]);
    log('>> custom_click_action id=' + id + ' inputs=' + JSON.stringify(Object.keys(value)) + ' innerLen=' + payload.length);
    bot._client.write('custom_click_action', { id, payload });
  } catch (e) { log('DIALOG handler err', e.message, e.stack && e.stack.split('\n')[1]); }
});

bot.on('resourcePack', (url, hash) => { log('RESOURCE_PACK requested', url, '-> accepting'); try { bot.acceptResourcePack(); } catch (e) { log('acceptRP err', e.message); } });
bot.on('login', () => log('LOGIN event (joined PLAY)'));
bot.on('kicked', (reason) => log('KICKED', JSON.stringify(reason)));
bot.on('error', (err) => log('ERROR', err && err.message));
bot.on('end', (reason) => { log('END', reason); setTimeout(()=>process.exit(0), 500); });

let phaseStarted = false;
async function runPhases() {
  if (phaseStarted) return; phaseStarted = true;
  const sleep = (ms) => new Promise(r => setTimeout(r, ms));
  log('SPAWNED at', JSON.stringify(bot.entity && bot.entity.position));
  await sleep(2500);

  const PHASE = process.env.PHASE || 'auth_tradebook';
  log('PHASE =', PHASE);

  if (dialogHandled) {
    log('Auth handled via config dialog; skipping chat /register');
  } else {
    log('>> /register (chat fallback)');
    bot.chat('/register ' + PW + ' ' + PW);
    await sleep(3500);
    log('>> /login');
    bot.chat('/login ' + PW);
    await sleep(3500);
  }

  if (PHASE === 'auth_only') { log('auth_only done; staying connected 15s'); await sleep(15000); return; }

  // Probe basic economy commands
  for (const c of (process.env.PROBE_CMDS || '/coins,/bal,/balance,/money,/skills').split(',')) {
    if (!c) continue;
    log('>> ' + c); bot.chat(c); await sleep(1500);
  }

  log('>> /tradebook');
  bot.chat('/tradebook');
  await sleep(4000);

  if (bot.currentWindow) {
    dumpWindow(bot.currentWindow, 'CURRENT-after-tradebook');
  } else {
    log('NO WINDOW open after /tradebook');
  }

  await sleep(3000);
  log('PHASES DONE. Keeping connection alive 20s for late packets.');
  await sleep(20000);
  log('DONE');
  bot.quit();
}

// Packet-level diagnostics for the configuration-phase stall
if (process.env.DEBUG_PKT) {
  bot._client.on('packet', (data, meta) => {
    if (meta.state === 'play' && process.env.DEBUG_PKT !== 'all') return; // focus on login/configuration
    let extra = '';
    if (meta.name === 'finish_configuration') extra = ' <<< FINISH_CONFIG';
    if (meta.name === 'show_dialog' || meta.name === 'clear_dialog' || meta.name === 'custom_payload') {
      extra = ' DATA=' + JSON.stringify(data);
    }
    log('PKT[' + meta.state + ']', meta.name, extra);
  });
  bot._client.on('state', (newState, oldState) => log('STATE', oldState, '->', newState));
  bot._client.on('error', (e) => log('CLIENT_ERROR', e && e.message, e && e.stack && e.stack.split('\n')[1]));
}

bot.once('spawn', runPhases);
bot.on('login', () => log('LOGIN event (joined server)'));
