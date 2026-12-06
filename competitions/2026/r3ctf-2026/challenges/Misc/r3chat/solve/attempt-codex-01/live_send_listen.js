const { ChatClient } = require("./asar/electron/chat-client.js");
const crypto = require("crypto");

function sleep(ms) { return new Promise(r => setTimeout(r, ms)); }

async function main() {
  const host = process.argv[2], port = Number(process.argv[3]);
  const body = process.argv.slice(4).join(" ") || "hello";
  const c = new ChatClient({ host, port });
  c.on("contacts", x => console.log("EV contacts", JSON.stringify(x)));
  c.on("dm", x => console.log("EV dm", JSON.stringify(x).slice(0, 2000)));
  c.on("messageUpdate", x => console.log("EV messageUpdate", JSON.stringify(x)));
  c.on("error", x => console.log("EV error", JSON.stringify(x)));
  c.on("presence", x => console.log("EV presence", JSON.stringify(x)));
  c.on("connection", x => console.log("EV connection", JSON.stringify(x)));
  const suffix = crypto.randomBytes(4).toString("hex");
  const username = `codex_${suffix}`;
  const password = crypto.randomBytes(8).toString("hex");
  const me = await c.register(username, password, `Codex ${suffix}`);
  console.log("me", JSON.stringify(me));
  const contacts = await c.getContacts();
  console.log("contacts", JSON.stringify(contacts));
  const bot = contacts.find(x => x.username && x.username.startsWith("sexygirl")) || contacts[0];
  console.log("target", JSON.stringify(bot));
  c._connectWS();
  await sleep(1000);
  console.log("sending", body);
  c.sendDM(bot.id, body, Date.now() & 0x7fffffff);
  await sleep(25000);
  process.exit(0);
}
main().catch(e => { console.error("ERR", e && e.stack || e); process.exit(1); });
