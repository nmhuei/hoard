<?php
$A=intval($argv[1]); $M=intval($argv[2]); $carry_len=intval($argv[3]); $groom=intval($argv[4]); $gsize=intval($argv[5]);
$ffi=FFI::cdef("uintptr_t ptr_const(const char* s);", __DIR__."/libptr.so");
function addr($s){global $ffi; return intval($ffi->ptr_const($s));}
$get=[]; for($i=0;$i<$groom;$i++) $get["g$i"] = str_repeat('G', $gsize);
$get['carry']=str_repeat('C',$carry_len);
$json=json_encode(['name'=>str_repeat('N',$A),'memo'=>str_repeat('M',$M),'created_at'=>1], JSON_THROW_ON_ERROR);
$note=json_decode($json,true,8,JSON_THROW_ON_ERROR);
$name=$note['name']; $memo=$note['memo'];
$nonce=bin2hex(random_bytes(16)); $carry=$get['carry']; $reserve=str_pad(substr($carry,0,255),255,' ');
$frame=folio_frame($name,$memo,$reserve);
printf("%x %x %x %x %x %x\n", addr($nonce), addr($frame['name']), addr($frame['memo']), addr($frame['reserve']), addr($name), addr($memo));
?>
