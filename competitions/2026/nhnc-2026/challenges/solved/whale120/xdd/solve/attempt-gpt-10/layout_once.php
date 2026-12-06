<?php
$A=intval($argv[1]); $M=intval($argv[2]); $carry_len=intval($argv[3] ?? 54); $groom=intval($argv[4] ?? 0); $gsize=intval($argv[5] ?? 39);
$ffi=FFI::cdef("uintptr_t ptr_const(const char* s);", __DIR__."/libptr.so");
function addr($s){global $ffi; return intval($ffi->ptr_const($s));}
// emulate GET globals allocated before JSON/file? allocate grooms and carry first
$get=[];
for($i=0;$i<$groom;$i++) $get["g$i"] = str_repeat(chr(65+($i%26)), $gsize);
$get['carry']=str_repeat('C',$carry_len);
// emulate note json decode: make strings via json_decode, not direct str_repeat refs
$json=json_encode(['name'=>str_repeat('N',$A),'memo'=>str_repeat('M',$M),'created_at'=>1], JSON_THROW_ON_ERROR);
$note=json_decode($json,true,8,JSON_THROW_ON_ERROR);
$name=is_string($note['name']??null)?$note['name']:'';
$memo=is_string($note['memo']??null)?$note['memo']:'';
$nonce=bin2hex(random_bytes(16));
$carry=$get['carry'];
$reserve=str_pad(substr($carry,0,255),255,' ');
$frame=folio_frame($name,$memo,$reserve);
printf("A=%d M=%d carry=%d groom=%d:%d\n",$A,$M,$carry_len,$groom,$gsize);
foreach(['name'=>$name,'memo'=>$memo,'nonce'=>$nonce,'carry'=>$carry,'reserve'=>$reserve,'fn'=>$frame['name'],'fm'=>$frame['memo'],'fr'=>$frame['reserve']] as $k=>$v){ printf("%s %d %x\n",$k,strlen($v),addr($v)); }
?>
