<?php
// Opens every connection string of cases.json for PHP : php run.php <cases.json> <out.json>
$encrypted = ['postgresql' => 'SELECT ssl::text FROM pg_stat_ssl WHERE pid = pg_backend_pid()', 'mysql' => "SHOW SESSION STATUS LIKE 'Ssl_cipher'", 'mariadb' => "SHOW SESSION STATUS LIKE 'Ssl_cipher'"];
$open = function (array $c, string $text, bool $probe) use ($encrypted): array {
    $db = new PDO($text, $c['user'], $c['password'], [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION, PDO::ATTR_TIMEOUT => 10]);
    $row = $db->query($encrypted[$c['database_kind']])->fetch(PDO::FETCH_NUM);
    $found = ['version' => PHP_MAJOR_VERSION . '.' . PHP_MINOR_VERSION . '.' . PHP_RELEASE_VERSION, 'encrypted' => !in_array(end($row), ['false', '', null], true)];
    if ($probe) {
        try {
            $db->exec('INSERT INTO am_items (id) VALUES (1)');
        } catch (PDOException $e) {
            $found['error'] = ['errorInfo[0]' => $e->errorInfo[0], 'errorInfo[1]' => $e->errorInfo[1]];
        }
    }
    return $found;
};
$results = [];
foreach (json_decode(file_get_contents($argv[1]), true) as $c) {
    if ($c['runner'] !== 'php') continue;
    $row = ['id' => $c['id']];
    try { $row += $open($c, $c['string'], true) + ['ok' => true]; } catch (Throwable $e) { $row += ['ok' => false, 'says' => $e->getMessage()]; }
    if ($c['tls']) try { $row['tls'] = $open($c, $c['tls'], false)['encrypted']; } catch (Throwable $e) { $row['tls_says'] = $e->getMessage(); }
    $results[] = $row;
}
file_put_contents($argv[2], json_encode($results, JSON_PRETTY_PRINT));
