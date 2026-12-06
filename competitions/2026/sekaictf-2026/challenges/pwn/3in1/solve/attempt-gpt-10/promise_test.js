Promise.resolve(1).then(x=>console.log('then',x));
Promise.try(()=>{console.log('trycb'); return 2}).then(x=>console.log('try then',x));
console.log('end');
