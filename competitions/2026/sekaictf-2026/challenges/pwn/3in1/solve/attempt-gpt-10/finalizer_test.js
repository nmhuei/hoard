let r = new FinalizationRegistry((held)=>{console.log('finalized', held)});
(function(){ let o={}; r.register(o,'held'); })();
gc();
console.log('after gc');
Promise.resolve().then(()=>console.log('microtask'));
