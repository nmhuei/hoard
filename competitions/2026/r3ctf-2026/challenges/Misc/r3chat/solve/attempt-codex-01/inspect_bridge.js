const fs = require("fs");
const vm = require("vm");

function fakeRequire(name) {
  if (name === "fs") return require("fs");
  if (name === "path") return require("path");
  if (name.includes("native-loader")) {
    return {
      bridgeForHost(host) {
        console.log("NATIVE bridgeForHost", host);
        if (host === "r3.chat") return 1;
        if (host === "accounts.google.com") return 2;
        return 0;
      },
      assetCacheRead(dir, key) { console.log("NATIVE assetCacheRead", dir, key); return Buffer.from("x"); },
      assetCacheWrite(dir, key, data) { console.log("NATIVE assetCacheWrite", dir, key, data.toString()); return true; },
    };
  }
  return {};
}

function load(file) {
  const src = fs.readFileSync(file, "utf8");
  const context = {
    console, require: fakeRequire, module: { exports: {} }, exports: {},
    __dirname: "/work/solve/attempt-codex-01/asar/electron", Buffer, URL,
  };
  vm.createContext(context);
  vm.runInContext(src, context, { timeout: 3000, filename: file });
  return context.module.exports;
}

const mod = load(process.argv[2]);
console.log("EXPORTS", Object.keys(mod));
for (const url of [
  "https://r3.chat/s/x",
  "https://accounts.google.com/o/oauth2/v2/auth",
  "r3gif://anything",
  "https://evil.test/",
]) {
  for (const name of ["isTrustedPreviewOrigin", "isAuthOrigin", "isGifOrigin", "preloadFor"]) {
    try { console.log(name, url, mod[name](url)); } catch (e) { console.log(name, url, "ERR", e.message); }
  }
}
const ipc = { handle(ch, fn) { console.log("HANDLE", ch); } };
mod.registerPreviewBridge(ipc, "/cache");
mod.registerAuthBridge(ipc, x => console.log("AUTHCB", x));
mod.registerGifBridge(ipc, x => console.log("GIFCB", x));
