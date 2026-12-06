function show(name, obj){
  try { console.log('## '+name+' '+Reflect.ownKeys(obj).map(String).sort().join('\n'+name+'.')); } catch(e){ console.log('ERR '+name+' '+e); }
}
show('global', globalThis);
show('console', console);
show('gc', gc);
