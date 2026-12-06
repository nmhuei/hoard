console.log('before import fd3');
import('/proc/self/fd/3').then(m=>console.log('ok')).catch(e=>console.log('err',e.name,e.message));
