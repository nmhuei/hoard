<?php
for ($i=0;$i<128;$i++) {
  $ch=chr($i);
  $r=folio_frame($ch,$ch,$ch);
  $n=$r['name']; $m=$r['memo'];
  if ($n !== $ch || $m !== $ch) printf("%02x -> name %s memo %s\n", $i, bin2hex($n), bin2hex($m));
}
?>
