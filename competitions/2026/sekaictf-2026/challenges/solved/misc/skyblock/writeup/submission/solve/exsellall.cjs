const mineflayer=require('mineflayer');
const USER='CodexRaw24392',PW='CodexPw-CodexRaw24392-2026';
const log=(...a)=>console.log(new Date().toISOString().slice(11,23),...a);
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const bot=mineflayer.createBot({host:'127.0.0.1',port:25568,username:USER,auth:'offline',version:'1.21.11',checkTimeoutInterval:60000});
let authDone=false;
function nbtSC(o){const p=[Buffer.from([0x0a])];for(const[k,v]of Object.entries(o)){const kb=Buffer.from(k),vb=Buffer.from(String(v));const kh=Buffer.alloc(3);kh[0]=8;kh.writeUInt16BE(kb.length,1);const vl=Buffer.alloc(2);vl.writeUInt16BE(vb.length,0);p.push(kh,kb,vl,vb);}p.push(Buffer.from([0]));return Buffer.concat(p);}
const nbt=require('prismarine-nbt');
bot._client.on('packet',(d,m)=>{if(m.name!=='show_dialog')return;try{const dlg=nbt.simplify(d.dialog);const id=((dlg.actions||[]).find(x=>x.action&&/\/submit$/.test(x.action.id||''))||{action:{}}).action.id;if(/authme|prejoin/.test(id||'')&&!authDone){authDone=true;const inputs=(dlg.inputs||[]).map(i=>i.key);const v={};for(const k of inputs)v[k]=PW;bot._client.write('custom_click_action',{id,payload:inputs.length?nbtSC(v):Buffer.from([0])});}}catch(e){}});
bot.on('message',m=>{try{const s=m.toString();if(s.trim()&&/coin|Coins|Listed|Claimed|cancel|reclaim|error|cannot/i.test(s))log('CHAT',s);}catch(e){}});
bot.on('end',r=>{log('END',r);setTimeout(()=>process.exit(0),300);});
function find(w,sub){for(const it of(w?w.slots:[])){if(!it)continue;if(JSON.stringify(it.customName||it.displayName||'').includes(sub))return it.slot;}return -1;}
function rodCount(){return bot.inventory.items().filter(i=>i.name==='fishing_rod').length;}
async function coins(){bot.chat('/coins');await sleep(900);}
async function sellOneRod(price){
  bot.chat('/tradebook');await sleep(3000);
  let w=bot.currentWindow;const cl=find(w,'Create Listing');if(cl<0){log('no create listing');return false;}
  bot.clickWindow(cl,0,0);await sleep(2500);
  w=bot.currentWindow;const slot=find(w,'Fishing Rod');if(slot<0){log('no rod in choose gui');if(bot.currentWindow)bot.closeWindow(bot.currentWindow);return false;}
  bot.clickWindow(slot,0,0);await sleep(2500);
  log('>> price',price);bot.chat(String(price));await sleep(3000);
  // claim
  bot.chat('/tradebook');await sleep(2800);w=bot.currentWindow;const cc=find(w,'Claim Coins');if(cc>=0){bot.clickWindow(cc,0,0);await sleep(2500);}
  if(bot.currentWindow)bot.closeWindow(bot.currentWindow);await sleep(600);
  return true;
}
async function main(){
  await sleep(3000);await coins();
  log('INV:',bot.inventory.items().map(i=>i.name+'x'+i.count).join(','));
  let rods=rodCount();log('fishing rods in inv:',rods);
  let sold=0;
  for(let i=0;i<rods+1 && rodCount()>0 && i<6;i++){
    log('--- selling rod',i+1,'(have '+rodCount()+') ---');
    await sellOneRod(1000000);sold++;await coins();
  }
  await coins();
  log('SOLD attempts',sold,'rods left',rodCount());
  log('FINAL'); await coins(); log('DONE');bot.quit();
}
bot.once('spawn',()=>{log('SPAWNED');main().catch(e=>log('ERR',e.message,e.stack&&e.stack.split('\n')[1]));});
