async function t(p, opts){ try{ let m= await import(p, opts); console.log('OK',p,JSON.stringify(m.default)); }catch(e){ console.log('ERR',p,e.name,e.message); } }
await t('/proc/self/stat',{with:{type:'json'}});
await t('/proc/self/maps',{with:{type:'json'}});
await t('/proc/self/maps');
await t('/proc/self/cmdline');
await t('/proc/sys/kernel/randomize_va_space',{with:{type:'json'}});
