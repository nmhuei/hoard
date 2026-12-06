<?php
declare(strict_types=1);
require __DIR__ . '/../src/common.php';
$ffi=FFI::cdef("uintptr_t ptr_const(const char* s);", __DIR__."/../../libptr.so");
function addr($s){global $ffi; return intval($ffi->ptr_const($s));}
function out($k,$v){ printf("%s %d %x\n",$k,strlen($v),addr($v)); }
$A = intval($_GET['A'] ?? '64');
$M = intval($_GET['M'] ?? (string)$A);
$g = intval($_GET['groom'] ?? '0');
$gs = intval($_GET['gsize'] ?? '32');
$carry_len = intval($_GET['carrylen'] ?? '54');
$tmp=[]; for($i=0;$i<$g;$i++) $tmp[] = str_repeat(chr(65+($i%26)), $gs);
$json=json_encode(['name'=>str_repeat('N',$A),'memo'=>str_repeat('M',$M),'created_at'=>1], JSON_THROW_ON_ERROR);
$note=json_decode($json,true,8,JSON_THROW_ON_ERROR);
$name=$note['name']; $memo=$note['memo'];
$nonce=bin2hex(random_bytes(16));
$carry=str_repeat('C',$carry_len);
$reserve=str_pad(substr($carry,0,255),255,' ');
$frame=folio_frame($name,$memo,$reserve);
header('Content-Type: text/plain');
out('name',$name); out('memo',$memo); out('nonce',$nonce); out('carry',$carry); out('reserve',$reserve); out('fn',$frame['name']); out('fm',$frame['memo']); out('fr',$frame['reserve']);
?>
