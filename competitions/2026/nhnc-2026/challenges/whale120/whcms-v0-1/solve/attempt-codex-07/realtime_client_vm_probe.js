const fs = require('fs');
const path = require('path');
const vm = require('vm');

const attempt = __dirname;
const srcPath = path.join(attempt, 'work/dist/dist/public/assets/realtime.js');
const outDir = path.join(attempt, 'realtime_client_vm_probe');
fs.mkdirSync(outDir, { recursive: true });
const source = fs.readFileSync(srcPath, 'utf8');

const events = [];
const elementListeners = {};
const elements = new Map();

function makeElement(id) {
  if (elements.has(id)) return elements.get(id);
  const elTarget = {
    id,
    value: id === 'realtime-token' ? 'TOKEN.PROBE' : id === 'process-name' ? 'probe-process' : '',
    textContent: '',
    innerText: '',
    innerHTML: '',
    disabled: false,
    dataset: {},
    style: {},
    classList: { add: (...a) => events.push(['classList.add', id, a]), remove: (...a) => events.push(['classList.remove', id, a]), toggle: (...a) => events.push(['classList.toggle', id, a]) },
    appendChild: (child) => events.push(['appendChild', id, child && child.tagName || child && child.id || typeof child]),
    prepend: (child) => events.push(['prepend', id, child && child.tagName || child && child.id || typeof child]),
    remove: () => events.push(['remove', id]),
    scrollIntoView: () => events.push(['scrollIntoView', id]),
    focus: () => events.push(['focus', id]),
    setAttribute: (name, value) => events.push(['setAttribute', id, name, value]),
    getAttribute: (name) => {
      events.push(['getAttribute', id, name]);
      if (id === '[data-realtime]' && name === 'data-realtime') return 'true';
      if (id === '[data-realtime]' && name === 'data-token') return 'TOKEN.PROBE';
      if (id === '[data-realtime]' && name === 'data-user') return 'whale';
      return '';
    },
    removeAttribute: (name) => events.push(['removeAttribute', id, name]),
    hasAttribute: (name) => (events.push(['hasAttribute', id, name]), false),
    insertAdjacentHTML: (where, html) => events.push(['insertAdjacentHTML', id, where, String(html).slice(0, 200)]),
    insertAdjacentElement: (where, child) => events.push(['insertAdjacentElement', id, where, child && child.id || child && child.tagName || typeof child]),
    replaceChildren: (...children) => events.push(['replaceChildren', id, children.length]),
    querySelector: (sel) => (events.push(['element.querySelector', id, sel]), makeElement(`${id} ${sel}`)),
    querySelectorAll: (sel) => (events.push(['element.querySelectorAll', id, sel]), []),
    addEventListener: (type, fn) => {
      events.push(['element.addEventListener', id, type]);
      (elementListeners[`${id}:${type}`] ||= []).push(fn);
    },
  };
  const el = new Proxy(elTarget, {
    get(target, prop) {
      if (prop in target) return target[prop];
      if (prop === Symbol.toPrimitive) return () => `[element ${id}]`;
      if (prop === 'toString') return () => `[element ${id}]`;
      if (prop === 'parentNode' || prop === 'parentElement') return makeElement(`${id}:parent`);
      if (prop === 'children') return [];
      if (prop === 'firstChild' || prop === 'lastChild') return null;
      if (prop === 'offsetWidth' || prop === 'offsetHeight' || prop === 'clientWidth' || prop === 'clientHeight') return 1;
      return (...args) => {
        events.push(['element.unknownMethod', id, String(prop), args.map((a) => typeof a === 'string' ? a.slice(0, 200) : typeof a)]);
        return undefined;
      };
    },
    set(target, prop, value) {
      target[prop] = value;
      events.push(['element.set', id, String(prop), typeof value === 'string' ? value.slice(0, 200) : typeof value]);
      return true;
    }
  });
  elements.set(id, el);
  return el;
}

const storage = {};
const sockets = [];
class FakeWebSocket {
  constructor(url) {
    this.url = url;
    this.readyState = 0;
    this.listeners = {};
    sockets.push(this);
    events.push(['WebSocket.new', url]);
    setImmediate(() => {
      this.readyState = 1;
      this._emit('open', {});
    });
  }
  addEventListener(type, fn) {
    events.push(['WebSocket.addEventListener', this.url, type]);
    (this.listeners[type] ||= []).push(fn);
  }
  send(data) {
    events.push(['WebSocket.send', data]);
  }
  close() {
    events.push(['WebSocket.close']);
    this.readyState = 3;
    this._emit('close', {});
  }
  _emit(type, ev) {
    for (const fn of this.listeners[type] || []) {
      try { fn(ev); } catch (e) { events.push(['listener.error', type, String(e && e.stack || e)]); }
    }
  }
}
FakeWebSocket.CONNECTING = 0;
FakeWebSocket.OPEN = 1;
FakeWebSocket.CLOSING = 2;
FakeWebSocket.CLOSED = 3;

const documentListeners = {};
const context = {
  console: { log: (...a) => events.push(['console.log', a]), error: (...a) => events.push(['console.error', a]) },
  window: {
    location: { protocol: 'https:', host: 'example.test', pathname: '/dashboard' },
    localStorage: {
      getItem: (k) => (events.push(['localStorage.getItem', k]), storage[k] || null),
      setItem: (k, v) => { events.push(['localStorage.setItem', k, v]); storage[k] = String(v); },
      removeItem: (k) => { events.push(['localStorage.removeItem', k]); delete storage[k]; },
    },
    setTimeout,
    clearTimeout,
  },
  document: {
    readyState: 'loading',
    body: makeElement('document.body'),
    documentElement: makeElement('document.documentElement'),
    addEventListener: (type, fn) => {
      events.push(['document.addEventListener', type]);
      (documentListeners[type] ||= []).push(fn);
    },
    getElementById: (id) => (events.push(['document.getElementById', id]), makeElement(id)),
    querySelector: (sel) => (events.push(['document.querySelector', sel]), makeElement(sel)),
    querySelectorAll: (sel) => (events.push(['document.querySelectorAll', sel]), []),
    createElement: (tag) => ({ tagName: tag, dataset: {}, style: {}, classList: { add() {}, remove() {} }, appendChild() {}, addEventListener() {} }),
  },
  WebSocket: FakeWebSocket,
  JSON,
  URL,
  setTimeout,
  clearTimeout,
  setInterval: (fn, ms) => (events.push(['setInterval', ms]), 1),
  clearInterval: (id) => events.push(['clearInterval', id]),
};
context.window.window = context.window;
context.window.document = context.document;
context.window.WebSocket = FakeWebSocket;
context.globalThis = context;

function fire(key, ev = {}) {
  for (const fn of elementListeners[key] || []) {
    try { fn(Object.assign({ preventDefault: () => events.push(['preventDefault', key]) }, ev)); }
    catch (e) { events.push(['event.error', key, String(e && e.stack || e)]); }
  }
}

let evalError = null;
try {
  vm.runInNewContext(source, context, { filename: 'realtime.js', timeout: 3000 });
  for (const fn of documentListeners.DOMContentLoaded || []) fn();
  for (const key of Object.keys(elementListeners)) {
    if (/click|submit|change/.test(key)) fire(key);
  }
  setTimeout(() => {
    for (const sock of sockets) {
      if (sock.readyState !== 1) {
        sock.readyState = 1;
        sock._emit('open', {});
      }
      sock._emit('message', { data: JSON.stringify({ type: 'status', ok: true, text: 'probe-status', count: 1 }) });
      sock._emit('message', { data: JSON.stringify({ type: 'message', text: 'probe-message' }) });
      sock._emit('message', { data: JSON.stringify({ type: 'process', ok: true }) });
    }
    const summary = {
      sourceBytes: source.length,
      socketUrls: sockets.map((s) => s.url),
      sends: events.filter((e) => e[0] === 'WebSocket.send').map((e) => {
        try { return JSON.parse(e[1]); } catch (_) { return e[1]; }
      }),
      storage,
      elementIds: Array.from(elements.keys()),
      eventCounts: events.reduce((acc, e) => (acc[e[0]] = (acc[e[0]] || 0) + 1, acc), {}),
      evalError,
    };
    fs.writeFileSync(path.join(outDir, 'report.json'), JSON.stringify({ summary, events }, null, 2) + '\n');
    fs.writeFileSync(path.join(outDir, 'summary.json'), JSON.stringify(summary, null, 2) + '\n');
    console.log(JSON.stringify(summary, null, 2));
  }, 3000);
} catch (e) {
  evalError = String(e && e.stack || e);
  const summary = { sourceBytes: source.length, socketUrls: [], sends: [], storage, elementIds: Array.from(elements.keys()), eventCounts: {}, evalError };
  fs.writeFileSync(path.join(outDir, 'report.json'), JSON.stringify({ summary, events }, null, 2) + '\n');
  fs.writeFileSync(path.join(outDir, 'summary.json'), JSON.stringify(summary, null, 2) + '\n');
  console.log(JSON.stringify(summary, null, 2));
}
