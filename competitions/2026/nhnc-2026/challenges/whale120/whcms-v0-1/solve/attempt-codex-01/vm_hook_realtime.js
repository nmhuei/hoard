#!/usr/bin/env node
const fs = require("fs");
const path = require("path");
const vm = require("vm");

const root = process.argv[2] || "/work";
const attempt = process.argv[3] || "solve/attempt-codex-01";
const jsPath = path.join(root, attempt, "visual_lsb_work/extract/dist/public/assets/realtime.js");
const outDir = path.join(root, attempt, "realtime_deobf");
fs.mkdirSync(outDir, { recursive: true });

let src = fs.readFileSync(jsPath, "utf8");
const marker = "}(function(_0x1e53b4,_0x32f9c0){";
if (!src.includes(marker)) {
  throw new Error("could not find post-decoder IIFE marker");
}
src = src.replace(
  marker,
  `}\n;const __orig_a0_0x54f3 = a0_0x54f3;\n` +
    `a0_0x54f3 = function(i,k){ const r = __orig_a0_0x54f3(i,k); __logDecode(i,k,r); return r; };\n` +
    `(function(_0x1e53b4,_0x32f9c0){`
);

const decoded = [];
const events = [];
const domReady = [];
const listeners = [];
const elements = new Map();

function cleanValue(v) {
  if (typeof v === "string") return v;
  if (typeof v === "number" || typeof v === "boolean" || v === null || v === undefined) return String(v);
  return Object.prototype.toString.call(v);
}

function makeElement(name) {
  if (elements.has(name)) return elements.get(name);
  const state = {
    value: name.includes("message") ? "hello" : name.includes("token") ? "dummy-token" : "",
    textContent: "",
    innerHTML: "",
    disabled: false,
    dataset: {},
    style: {},
  };
  const fn = function () {};
  const proxy = new Proxy(fn, {
    get(_target, prop) {
      if (prop === Symbol.toPrimitive) return () => "";
      if (prop === "toString") return () => `[stub ${name}]`;
      if (prop in state) return state[prop];
      if (prop === "classList") {
        return {
          add: (...args) => events.push({ type: "classList.add", name, args: args.map(cleanValue) }),
          remove: (...args) => events.push({ type: "classList.remove", name, args: args.map(cleanValue) }),
          toggle: (...args) => events.push({ type: "classList.toggle", name, args: args.map(cleanValue) }),
        };
      }
      if (prop === "addEventListener") {
        return (ev, cb) => {
          events.push({ type: "element.addEventListener", name, event: ev });
          if (typeof cb === "function") listeners.push({ name, ev, cb });
        };
      }
      if (prop === "getAttribute") {
        return (attr) => {
          events.push({ type: "element.getAttribute", name, attr });
          if (attr === "data-token") return "dummy-token";
          if (attr === "data-user") return "reader";
          return "";
        };
      }
      if (["appendChild", "prepend", "append", "remove", "focus", "scrollTo", "setAttribute"].includes(prop)) {
        return (...args) => {
          events.push({ type: `element.${String(prop)}`, name, args: args.map(cleanValue) });
          return makeElement(`${name}.${String(prop)}Result`);
        };
      }
      return makeElement(`${name}.${String(prop)}`);
    },
    set(_target, prop, value) {
      state[prop] = value;
      events.push({ type: "element.set", name, prop: String(prop), value: cleanValue(value) });
      return true;
    },
    apply(_target, _thisArg, args) {
      events.push({ type: "element.call", name, args: args.map(cleanValue) });
      return makeElement(`${name}()`);
    },
  });
  elements.set(name, proxy);
  return proxy;
}

class StubWebSocket {
  constructor(url) {
    this.url = url;
    this.readyState = 1;
    events.push({ type: "WebSocket.new", url: cleanValue(url) });
  }
  addEventListener(ev, cb) {
    events.push({ type: "WebSocket.addEventListener", event: ev });
    if (ev === "open" && typeof cb === "function") {
      try {
        cb({});
      } catch (e) {
        events.push({ type: "WebSocket.openCallback.error", error: e.stack || String(e) });
      }
    }
  }
  send(data) {
    events.push({ type: "WebSocket.send", data: cleanValue(data) });
  }
  close() {
    events.push({ type: "WebSocket.close" });
  }
}
StubWebSocket.OPEN = 1;
StubWebSocket.CONNECTING = 0;
StubWebSocket.CLOSING = 2;
StubWebSocket.CLOSED = 3;

const documentStub = {
  readyState: "complete",
  addEventListener(ev, cb) {
    events.push({ type: "document.addEventListener", event: ev });
    if (ev === "DOMContentLoaded" && typeof cb === "function") domReady.push(cb);
  },
  querySelector(sel) {
    events.push({ type: "document.querySelector", selector: sel });
    return makeElement(`query:${sel}`);
  },
  querySelectorAll(sel) {
    events.push({ type: "document.querySelectorAll", selector: sel });
    return [];
  },
  getElementById(id) {
    events.push({ type: "document.getElementById", id });
    return makeElement(`id:${id}`);
  },
  createElement(tag) {
    events.push({ type: "document.createElement", tag });
    return makeElement(`create:${tag}`);
  },
};

const context = {
  console,
  document: documentStub,
  WebSocket: StubWebSocket,
  JSON,
  URL,
  URLSearchParams,
  clearTimeout: (id) => events.push({ type: "clearTimeout", id }),
  setTimeout: (_cb, ms) => {
    events.push({ type: "setTimeout", ms });
    return 1;
  },
  setInterval: (_cb, ms) => {
    events.push({ type: "setInterval", ms });
    return 2;
  },
  clearInterval: (id) => events.push({ type: "clearInterval", id }),
  __logDecode(i, k, r) {
    decoded.push({ i, key: k, value: r });
  },
};
context.window = context;
context.self = context;
context.location = {
  protocol: "http:",
  host: "localhost:3000",
  origin: "http://localhost:3000",
  pathname: "/dashboard",
};
context.navigator = { userAgent: "codex-vm" };

let evalError = null;
try {
  vm.runInNewContext(src, context, { filename: "realtime.js", timeout: 5000 });
} catch (e) {
  evalError = e.stack || String(e);
  events.push({ type: "eval.error", error: evalError });
}

for (const cb of domReady) {
  try {
    cb({});
  } catch (e) {
    events.push({ type: "domready.error", error: e.stack || String(e) });
  }
}

for (const item of listeners.slice(0, 80)) {
  if (!["submit", "click"].includes(item.ev)) continue;
  try {
    item.cb({ preventDefault() { events.push({ type: "event.preventDefault", name: item.name, ev: item.ev }); } });
  } catch (e) {
    events.push({ type: "listener.error", name: item.name, ev: item.ev, error: e.stack || String(e) });
  }
}

const unique = [];
const seen = new Set();
for (const d of decoded) {
  const key = `${d.key}\0${d.value}`;
  if (!seen.has(key)) {
    seen.add(key);
    unique.push(d);
  }
}
const interesting = unique.filter((d) =>
  /auth|token|admin|whale|member|process|message|sign|role|user|socket|ws|websocket|upload|dashboard|sid|cookie|secret|key|error|open|close|send|type|status|connect|\//i.test(d.value)
);

fs.writeFileSync(path.join(outDir, "vm_decoded_strings.json"), JSON.stringify(unique, null, 2));
fs.writeFileSync(path.join(outDir, "vm_interesting_strings.json"), JSON.stringify(interesting, null, 2));
fs.writeFileSync(path.join(outDir, "vm_events.json"), JSON.stringify(events, null, 2));
fs.writeFileSync(
  path.join(outDir, "vm_interesting_strings.txt"),
  interesting.map((d) => `${String(d.i)} key=${JSON.stringify(d.key)} value=${JSON.stringify(d.value)}`).join("\n") + "\n"
);

console.log(`[+] js ${jsPath}`);
console.log(`[+] decoded calls ${decoded.length}`);
console.log(`[+] unique decoded ${unique.length}`);
console.log(`[+] interesting decoded ${interesting.length}`);
console.log(`[+] events ${events.length}`);
if (evalError) console.log(`[!] eval error ${evalError.split("\n")[0]}`);
for (const d of interesting.slice(0, 120)) {
  console.log(`    i=${d.i} key=${JSON.stringify(d.key)} value=${JSON.stringify(d.value)}`);
}
for (const ev of events.filter((e) => /WebSocket|querySelector|getElementById|send|error/.test(e.type)).slice(0, 80)) {
  console.log(`    event ${JSON.stringify(ev)}`);
}
