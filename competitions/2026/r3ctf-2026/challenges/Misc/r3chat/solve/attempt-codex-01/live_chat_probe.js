const { ChatClient } = require("./asar/electron/chat-client.js");
const crypto = require("crypto");

async function main() {
  const host = process.argv[2], port = Number(process.argv[3]);
  const c = new ChatClient({ host, port });
  c.on("contacts", x => console.log("EV contacts", JSON.stringify(x)));
  c.on("dm", x => console.log("EV dm", JSON.stringify(x)));
  c.on("error", x => console.log("EV error", JSON.stringify(x)));
  const suffix = crypto.randomBytes(4).toString("hex");
  const username = `codex_${suffix}`;
  const password = crypto.randomBytes(8).toString("hex");
  console.log("registering", username);
  const me = await c.register(username, password, `Codex ${suffix}`);
  console.log("me", JSON.stringify(me));
  const contacts = await c.getContacts();
  console.log("contacts", JSON.stringify(contacts));
  process.exit(0);
}
main().catch(e => { console.error("ERR", e && e.stack || e); process.exit(1); });
