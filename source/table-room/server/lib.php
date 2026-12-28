<?php
// Database helpers shared by api.php and setup.php.
declare(strict_types=1);

function db(array $c): PDO {
    return new PDO("mysql:host={$c['db_host']};dbname={$c['db_name']};charset=utf8mb4", $c['db_user'], $c['db_pass'], [
        PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
        PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
        PDO::ATTR_EMULATE_PREPARES => false,
        PDO::ATTR_TIMEOUT => 10,
    ]);
}
function run(PDO $db, string $sql, array $args = []): PDOStatement {
    $st = $db->prepare($sql);
    $st->execute($args);
    return $st;
}
function install(PDO $db): void {
    $end = 'ENGINE=InnoDB DEFAULT CHARSET=utf8mb4';
    $db->exec("CREATE TABLE IF NOT EXISTS bnb_table (id TINYINT PRIMARY KEY, rev BIGINT NOT NULL, player_key CHAR(32) NOT NULL, steward_hash CHAR(64) NOT NULL) $end");
    $db->exec("CREATE TABLE IF NOT EXISTS bnb_hero (id VARCHAR(24) PRIMARY KEY, rev BIGINT NOT NULL, data MEDIUMTEXT NOT NULL) $end");
    $db->exec("CREATE TABLE IF NOT EXISTS bnb_msg (id BIGINT AUTO_INCREMENT PRIMARY KEY, private TINYINT NOT NULL, data TEXT NOT NULL) $end");
}
// New invite links replace old ones. Characters and chat stay.
function new_links(PDO $db): array {
    $player = bin2hex(random_bytes(16));
    $steward = bin2hex(random_bytes(16));
    run($db, 'INSERT INTO bnb_table (id, rev, player_key, steward_hash) VALUES (1, 1, ?, ?)
              ON DUPLICATE KEY UPDATE rev = rev + 1, player_key = VALUES(player_key), steward_hash = VALUES(steward_hash)',
        [$player, hash('sha256', $steward)]);
    return ['player' => $player, 'steward' => $steward];
}
