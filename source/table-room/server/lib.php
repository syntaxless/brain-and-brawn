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
    $db->exec("CREATE TABLE IF NOT EXISTS bnb_table (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(60) NOT NULL, rev BIGINT NOT NULL, player_key CHAR(32) NOT NULL UNIQUE, steward_hash CHAR(64) NOT NULL UNIQUE) $end");
    $db->exec("CREATE TABLE IF NOT EXISTS bnb_hero (table_id INT NOT NULL, id VARCHAR(24) NOT NULL, rev BIGINT NOT NULL, data MEDIUMTEXT NOT NULL, PRIMARY KEY (table_id, id)) $end");
    $db->exec("CREATE TABLE IF NOT EXISTS bnb_msg (id BIGINT AUTO_INCREMENT PRIMARY KEY, table_id INT NOT NULL, private TINYINT NOT NULL, data TEXT NOT NULL, KEY by_table (table_id, id)) $end");
    $db->exec("CREATE TABLE IF NOT EXISTS bnb_setting (name VARCHAR(32) PRIMARY KEY, value VARCHAR(255) NOT NULL) $end");
}
// The Steward password is shared by the people who run games. Only its hash is kept.
const MIN_PASSWORD = 8;
function steward_password_matches(PDO $db, string $try): bool {
    $hash = run($db, "SELECT value FROM bnb_setting WHERE name = 'steward_password'")->fetchColumn();
    return $hash !== false && password_verify($try, $hash);
}
function keys(): array {
    return ['player' => bin2hex(random_bytes(16)), 'steward' => bin2hex(random_bytes(16))];
}
// Every game table has its own characters, chat and pair of invite links.
function add_table(PDO $db, string $name): array {
    $k = keys();
    run($db, 'INSERT INTO bnb_table (name, rev, player_key, steward_hash) VALUES (?, 1, ?, ?)',
        [$name, $k['player'], hash('sha256', $k['steward'])]);
    return $k;
}
// New invite links replace old ones. Characters and chat stay.
function new_links(PDO $db, int $table): ?array {
    $k = keys();
    $st = run($db, 'UPDATE bnb_table SET rev = rev + 1, player_key = ?, steward_hash = ? WHERE id = ?',
        [$k['player'], hash('sha256', $k['steward']), $table]);
    return $st->rowCount() ? $k : null;
}
