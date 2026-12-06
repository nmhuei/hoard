<?php
$ffi=FFI::cdef("uintptr_t ptr_const(const char* s);", __DIR__."/libptr.so");
function addr($s){global $ffi; return intval($ffi->ptr_const($s));}
function one($A,$M){
  $name=str_repeat('N',$A);
  $memo=str_repeat('M',$M);
  $nonce=bin2hex(random_bytes(16));
  $carry=str_repeat('C',54);
  $reserve=str_pad(substr($carry,0,255),255,' ');
  $frame=folio_frame($name,$memo,$reserve);
  printf("A=%3d M=%3d | inN=%x inM=%x nonce=%x carry=%x reserve=%x | fn=%x fm=%x fr=%x\n",
    $A,$M,addr($name),addr($memo),addr($nonce),addr($carry),addr($reserve),addr($frame['name']),addr($frame['memo']),addr($frame['reserve']));
}
foreach ([0,1,8,16,24,32,40,48,56,64,72,80,88,96,104,112,120,128,160,192,224,248,256,280,300,320,384,512] as $A) {
  one($A, $A);
}
?>
