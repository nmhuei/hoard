// Concat species wrap can create a hidden indexed element at 2^32-1. Defining
// an ordinary property with the same name makes Reflect.ownKeys return a
// duplicate key, but common copying/freezing paths stayed bounded in this probe.
let vals = [{ i: 0 }, { i: 1 }, { i: 2 }, { i: 3 }];
let target = [];
target.length = 0xfffffffd;
let a = [vals[0]];
a.constructor = { [Symbol.species]: function () { return target; } };
let r = a.concat(vals.slice(1));
r.length = 0xffffffff;
Object.defineProperty(r, "4294967295", { value: "ordinary", enumerable: true, configurable: true, writable: true });
console.log(Reflect.ownKeys(r).join(','));
console.log(Object.getOwnPropertyNames(r).join(','));
console.log([...Object.keys({ ...r })].join(','));
