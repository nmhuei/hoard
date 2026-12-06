const { ChatClient } = require("./asar/electron/chat-client.js");
const native = require("./asar/electron/native-loader.js");

console.log("ChatClient", typeof ChatClient);
console.log("prototype", Object.getOwnPropertyNames(ChatClient.prototype));
console.log("native exports", Object.keys(native).sort());

const host = process.argv[2] || "127.0.0.1";
const port = Number(process.argv[3] || 8443);
try {
  const c = new ChatClient({ host, port });
  console.log("constructed object-style", Object.keys(c), c);
} catch (e) {
  console.log("construct object-style error", e.message);
}
try {
  const c = new ChatClient(host, port);
  console.log("constructed positional", Object.keys(c), c);
} catch (e) {
  console.log("construct positional error", e.message);
}
