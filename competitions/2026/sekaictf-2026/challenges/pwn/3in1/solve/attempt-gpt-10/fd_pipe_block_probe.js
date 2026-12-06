// In the real QEMU challenge path, /proc/self/fdinfo shows fds 3/4/5 are an
// internal pipe inherited by js.real. Dynamic-importing fd 3 or 4 blocks on
// that pipe; fd 5 fails to open. This did not become a write/code primitive.
console.log("before fd3 import");
import('/proc/self/fd/3')
  .then(m => console.log('fd3 ok', Object.keys(m).join(',')))
  .catch(e => console.log('fd3 err', e.name, e.message));
