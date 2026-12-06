const fs = require("fs");
const vm = require("vm");

function anyStub(name = "stub") {
  const fn = function () { return anyStub(name); };
  return new Proxy(fn, {
    get(_target, prop) {
      if (prop === "then") return undefined;
      if (prop === "toString") return () => `[${name}]`;
      if (prop === "valueOf") return () => 1;
      return anyStub(`${name}.${String(prop)}`);
    },
    apply() { return anyStub(`${name}()`); },
    construct() { return anyStub(`new ${name}`); },
  });
}

function fakeRequire(name) {
  if (name === "fs") return require("fs");
  if (name === "path") return require("path");
  if (name === "os") return require("os");
  if (name === "url") return require("url");
  if (name === "crypto") return require("crypto");
  if (name === "electron") {
    return {
      app: { whenReady: () => ({ then: () => ({ catch: () => {} }) }), on() {}, quit() {}, getPath() { return "/tmp"; } },
      BrowserWindow: anyStub("BrowserWindow"),
      ipcMain: { handle(ch) { console.log("IPC_HANDLE", ch); }, on(ch) { console.log("IPC_ON", ch); } },
      session: anyStub("session"),
      protocol: anyStub("protocol"),
      shell: anyStub("shell"),
    };
  }
  return anyStub(`require(${name})`);
}

const file = process.argv[2];
const src = fs.readFileSync(file, "utf8");
const m = src.match(/const\s+(_0x[0-9a-f]+)\s*=\s*(_0x[0-9a-f]+)\s*;/) || src.match(/function\s+(_0x[0-9a-f]+)\s*\([^)]*\)\s*\{[\s\S]{0,200}?const\s+(_0x[0-9a-f]+)=/);
const alias = m ? (m[2] || m[1]) : null;
const context = {
  console,
  require: fakeRequire,
  module: { exports: {} },
  exports: {},
  __dirname: "/work/solve/attempt-codex-01/asar/electron",
  process: { env: {}, platform: "linux", argv: [], versions: {}, cwd: () => "/tmp" },
  Buffer,
  URL,
  setTimeout() {},
  clearTimeout() {},
};
vm.createContext(context);
try {
  vm.runInContext(src, context, { timeout: 3000, filename: file });
} catch (e) {
  console.log("EVAL_ERROR", e && e.message);
}
if (!alias || typeof context[alias] !== "function") {
  console.log("NO_DECODER", alias);
  process.exit(0);
}
console.log("DECODER", alias);
for (let i = 0; i < 0x800; i++) {
  try {
    const v = context[alias](i);
    if (typeof v === "string" && /[A-Za-z0-9_./:-]{3,}/.test(v)) console.log(i.toString(16), v);
  } catch {}
}
