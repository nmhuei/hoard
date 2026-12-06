<?php
declare(strict_types=1);
require __DIR__ . '/../src/common.php';
$ffi=FFI::cdef("uintptr_t ptr_const(const char* s);", __DIR__."/../../libptr.so");
function addr($s){global $ffi; return intval($ffi->ptr_const($s));}
function out($k,$v){ if(is_string($v)) printf("%s %d %x\n",$k,strlen($v),addr($v)); }
$id = $_GET['id'] ?? '';
if (!is_string($id) || !preg_match('/\A[a-f0-9]{32}\z/', $id)) { http_response_code(404); exit('Not found'); }
$path = note_path($id);
if (!is_file($path)) { http_response_code(404); exit('Not found'); }
$note = json_decode((string) file_get_contents($path), true, 8, JSON_THROW_ON_ERROR);
$name = is_string($note['name'] ?? null) ? $note['name'] : '';
$memo = is_string($note['memo'] ?? null) ? $note['memo'] : '';
$nonce = bin2hex(random_bytes(16));
$carry = $_GET['carry'] ?? '';
if (!is_string($carry)) { $carry = ''; }
$reserve = str_pad(substr($carry, 0, 255), 255, ' ');
$frame = folio_frame($name, $memo, $reserve);
header('Content-Type: text/plain');
out('name',$name); out('memo',$memo); out('nonce',$nonce); out('carry',$carry); out('reserve',$reserve); out('fn',$frame['name']); out('fm',$frame['memo']); out('fr',$frame['reserve']);
foreach($_GET as $k=>$v){ if(is_string($v)) out('get_'.$k,$v); }
?>
