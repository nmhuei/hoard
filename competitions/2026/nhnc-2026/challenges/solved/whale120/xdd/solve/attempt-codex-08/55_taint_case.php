<?php
declare(strict_types=1);

$name = base64_decode($argv[1], true);
$memo = base64_decode($argv[2], true);
$reserve = base64_decode($argv[3], true);
if ($name === false || $memo === false || $reserve === false) {
    fwrite(STDERR, "bad base64\n");
    exit(2);
}

$out = [
    'ok' => false,
    'input_lens' => ['name' => strlen($name), 'memo' => strlen($memo), 'reserve' => strlen($reserve)],
];
try {
    $frame = folio_frame($name, $memo, $reserve);
    $out['ok'] = true;
    foreach (['name', 'memo', 'reserve'] as $key) {
        $val = $frame[$key] ?? null;
        $out[$key] = is_string($val) ? [
            'len' => strlen($val),
            'b64' => base64_encode($val),
            'head_hex' => bin2hex(substr($val, 0, 96)),
        ] : ['non_string' => gettype($val)];
    }
} catch (Throwable $e) {
    $out['error'] = get_class($e) . ': ' . $e->getMessage();
}
echo json_encode($out, JSON_UNESCAPED_SLASHES) . "\n";
