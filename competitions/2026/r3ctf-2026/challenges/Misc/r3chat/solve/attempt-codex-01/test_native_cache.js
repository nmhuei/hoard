const fs = require("fs");
const path = require("path");
const native = require("./asar/electron/native-loader.js");

const base = path.resolve("solve/attempt-codex-01/native-cache-test/cache");
const out = path.resolve("solve/attempt-codex-01/native-cache-test/out.txt");
try { fs.rmdirSync(path.dirname(base), { recursive: true }); } catch {}
fs.mkdirSync(base, { recursive: true });
fs.writeFileSync(out, "SECRET_NONCE_abc123");

console.log("exports", Object.keys(native).sort());
for (const h of ["r3.chat", "accounts.google.com", "tenor.com", "evil.test", "r3.chat.evil.test"]) {
  try { console.log("bridgeForHost", h, native.bridgeForHost(h)); } catch (e) { console.log("bridgeForHost err", h, e.message); }
}
for (const key of ["plain", "../out.txt", "../../out.txt", "/etc/passwd", "..%2fout.txt"]) {
  try {
    console.log("READ", JSON.stringify(key), native.assetCacheRead(base, key).toString("utf8").slice(0, 120));
  } catch (e) {
    console.log("READ_ERR", JSON.stringify(key), e.message);
  }
}
for (const key of ["plain-write", "../written.txt", "../../written2.txt", "/tmp/r3chat-write-test"]) {
  try {
    const ok = native.assetCacheWrite(base, key, Buffer.from("WRITE_NONCE_xyz"), true);
    console.log("WRITE", JSON.stringify(key), ok);
  } catch (e) {
    console.log("WRITE_ERR", JSON.stringify(key), e.message);
  }
}
for (const p of [
  path.join(base, "plain-write"),
  path.resolve(base, "../written.txt"),
  path.resolve(base, "../../written2.txt"),
  "/tmp/r3chat-write-test",
]) {
  console.log("EXISTS", p, fs.existsSync(p) ? fs.readFileSync(p, "utf8") : "no");
}
