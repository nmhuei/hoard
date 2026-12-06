<?php
declare(strict_types=1);

$in_path = $argv[1] ?? '';
$out_path = $argv[2] ?? '';
if ($in_path === '' || $out_path === '') {
    fwrite(STDERR, "usage: php 20_folio_call.php cases.json results.json\n");
    exit(2);
}

$cases = json_decode((string) file_get_contents($in_path), true, 512, JSON_THROW_ON_ERROR);
$results = [];
foreach ($cases as $case) {
    $name = base64_decode((string) $case['name_b64'], true);
    $memo = base64_decode((string) $case['memo_b64'], true);
    $reserve = base64_decode((string) $case['reserve_b64'], true);
    if ($name === false || $memo === false || $reserve === false) {
        $results[] = [
            'id' => $case['id'] ?? 'unknown',
            'label' => $case['label'] ?? 'unknown',
            'error' => 'bad base64',
        ];
        continue;
    }
    try {
        $frame = folio_frame($name, $memo, $reserve);
        $results[] = [
            'id' => $case['id'],
            'label' => $case['label'],
            'reserve_len' => strlen($reserve),
            'name_b64' => base64_encode((string) ($frame['name'] ?? '')),
            'memo_b64' => base64_encode((string) ($frame['memo'] ?? '')),
        ];
    } catch (Throwable $e) {
        $results[] = [
            'id' => $case['id'],
            'label' => $case['label'],
            'reserve_len' => strlen($reserve),
            'error' => get_class($e) . ':' . $e->getMessage(),
        ];
    }
}

$json = json_encode($results, JSON_THROW_ON_ERROR | JSON_PRETTY_PRINT);
echo "__FOLIO_RESULT_BEGIN__\n", $json, "\n__FOLIO_RESULT_END__\n";
file_put_contents($out_path, $json);
