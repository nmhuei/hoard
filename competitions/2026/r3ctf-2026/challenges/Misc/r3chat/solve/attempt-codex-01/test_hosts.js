const native = require("./asar/electron/native-loader.js");
const hosts = [
  "r3.chat",
  "r3chat",
  "r3chat.local",
  "r3chat.localhost",
  "r3chat.app",
  "r3ctf.com",
  "r3.cafe",
  "r3.dev",
  "r3chat.com",
  "sexygirl-dm-preview",
  "sexygirl.example",
  "tenor.com",
  "media.tenor.com",
  "accounts.google.com",
  "google.com",
  "www.google.com",
  "mail.google.com",
  "docs.google.com",
  "storage.googleapis.com",
  "googleusercontent.com",
  "sites.google.com",
  "script.google.com",
  "translate.google.com",
  "www.google.com.evil.test",
  "localhost",
  "127.0.0.1",
];
for (const h of hosts) {
  try { console.log(h, native.bridgeForHost(h)); } catch (e) { console.log(h, "ERR", e.message); }
}
