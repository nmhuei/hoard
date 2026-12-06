const mineflayer=require('mineflayer');
const USER='CodexRaw24392',PW='CodexPw-CodexRaw24392-2026';
const PRICE=process.env.PRICE||'1000000';
const ITEMNAME=process.env.ITEM||'Fishing Rod';
const log=(...a)=>console.log(new Date().toISOString().slice(11,23),...a);
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const bot=mineflayer.createBot({host:'127.0.0.1',port:25568,username:USER,auth:'offline',version:'1.21.11',checkTimeoutInterval:60000});
let authDone=false;
function nbtSC(o){const p=[Buffer.from([0x0a])];for(const[k,v]of Object.entries(o)){const kb=Buffer.from(k),vb=Buffer.from(String(v));const kh=Buffer.alloc(3);kh[0]=8;kh.writeUInt16BE(kb.length,1);const vl=Buffer.alloc(2);vl.writeUInt16BE(vb.length,0);p.push(kh,kb,vl,vb);}p.push(Buffer.from([0]));return Buffer.concat(p);}
const nbt=require('prismarine-nbt');
bot._client.on('packet',(d,m)=>{if(m.name!=='show_dialog')return;try{const dlg=nbt.simplify(d.dialog);const id=((dlg.actions||[]).find(x=>x.action&&/\/submit$/.test(x.action.id||''))||{action:{}}).action.id;if(/authme|prejoin/.test(id||'')&&!authDone){authDone=true;const inputs=(dlg.inputs||[]).map(i=>i.key);const v={};for(const k of inputs)v[k]=PW;bot._client.write('custom_click_action',{id,payload:inputs.length?nbtSC(v):Buffer.from([0])});}}catch(e){}});
bot.on('message',m=>{try{const s=m.toString();if(s.trim())log('CHAT',s);}catch(e){}});
bot.on('windowOpen',w=>{log('WINOPEN '+JSON.stringify(w.title));});
bot.on('end',r=>{log('END',r);setTimeout(()=>process.exit(0),300);});
function find(w,sub){for(const it of(w?w.slots:[])){if(!it)continue;if(JSON.stringify(it.customName||it.displayName||'').includes(sub))return it.slot;}return -1;}
async function coins(){bot.chat('/coins');await sleep(1000);}
async function main(){
  await sleep(3000);await coins();
  bot.chat('/tradebook');await sleep(3500);
  let w=bot.currentWindow;const cl=find(w,'Create Listing');bot.clickWindow(cl,0,0);await sleep(2800);
  w=bot.currentWindow;const slot=find(w,ITEMNAME);
  log('listing item',ITEMNAME,'at slot',slot,'price',PRICE);
  if(slot<0){log('item not found');bot.quit();return;}
  bot.clickWindow(slot,0,0);await sleep(2500);
  log('>> sending price via chat:',PRICE);
  bot.chat(PRICE);await sleep(3500);
  // maybe a quantity prompt follows -> send 1
  log('>> sending qty 1 (in case)');bot.chat('1');await sleep(3500);
  await coins();
  // Claim Coins
  bot.chat('/tradebook');await sleep(3000);w=bot.currentWindow;const cc=find(w,'Claim Coins');log('claim slot',cc);if(cc>=0){bot.clickWindow(cc,0,0);await sleep(2500);}
  await coins();
  // Your Listings
  bot.chat('/tradebook');await sleep(3000);w=bot.currentWindow;const yl=find(w,'Your Listings');if(yl>=0){bot.clickWindow(yl,0,0);await sleep(2500);const cw=bot.currentWindow;if(cw){log('YOUR LISTINGS:');cw.slots.forEach((it,i)=>{if(it&&it.name!=='arrow'&&it.name!=='stone_pickaxe')log('  s'+i,it.name,JSON.stringify(it.customName||it.displayName),JSON.stringify(it.customLore));});}}
  await sleep(1500);log('FINAL'); await coins(); log('DONE');bot.quit();
}
bot.once('spawn',()=>{log('SPAWNED');main().catch(e=>log('ERR',e.message,e.stack&&e.stack.split('\n')[1]));});
