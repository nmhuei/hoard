console.error('HOOK LOADED', process.argv);
const Module=require('module');
const orig=Module._load;
Module._load=function(req,parent,isMain){ console.error('LOAD',req); return orig.apply(this,arguments); };
