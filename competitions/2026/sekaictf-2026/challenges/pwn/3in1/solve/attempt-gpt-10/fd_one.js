console.log('before fd',5);
import('/proc/self/fd/5').then(m=>console.log('OK',5,Object.keys(m).join(','))).catch(e=>console.log('ERR',5,e.name,e.message));
