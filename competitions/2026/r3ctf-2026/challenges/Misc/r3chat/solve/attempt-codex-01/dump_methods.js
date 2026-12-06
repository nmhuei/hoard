const { ChatClient } = require('./asar/electron/chat-client.js');
for (const name of ['_request','register','login','getContacts','uploadAvatar','avatarDataUrl','_openSimple']) {
 const f=ChatClient.prototype[name];
 console.log('\n==', name, typeof f);
 if (f) console.log(String(f).slice(0,4000));
}
