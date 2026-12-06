let a=[]; a.push(a); let m=new Map(); m.set('x', m); let ta=new Uint8Array(4);
for (let x of [a,m,ta, ta.buffer]) { try { console.log('String', String(x)); } catch(e) { console.log('E',e); } try { console.log('JSON', JSON.stringify(x)); } catch(e) { console.log('JE',e.name,e.message); } }
console.log('console values:', a,m,ta,ta.buffer);
