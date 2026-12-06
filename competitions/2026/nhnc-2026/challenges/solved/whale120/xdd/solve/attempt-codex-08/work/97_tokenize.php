<?php
$out = [];
foreach (array_slice($argv, 1) as $path) {
    $src = file_get_contents($path);
    if ($src === false) {
        $out[$path] = ["error" => "read failed"];
        continue;
    }
    $tokens = token_get_all($src);
    $rows = [];
    foreach ($tokens as $tok) {
        if (is_array($tok)) {
            $rows[] = ["id" => token_name($tok[0]), "text" => $tok[1], "line" => $tok[2]];
        } else {
            $rows[] = ["id" => "CHAR", "text" => $tok, "line" => null];
        }
    }
    $out[$path] = $rows;
}
echo json_encode($out, JSON_UNESCAPED_SLASHES);
