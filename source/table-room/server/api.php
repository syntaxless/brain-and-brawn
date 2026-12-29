<?php
// Brain & Brawn table room: the whole server. PHP 8 and MySQL or MariaDB.
declare(strict_types=1);
ini_set('display_errors', '0');
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');

const DICE = ['1','1d4','1d6','1d8','1d10','1d12','2d4','2d6','3d4','2d8','3d6','1d20','2d10','2d12','3d8','3d10','3d12'];
const MAX_HEROES = 24;

class Refused extends Exception {}
function refuse(string $why, int $status = 400): never { throw new Refused($why, $status); }

function str(mixed $v, int $max = 200): string {
    return is_scalar($v) ? mb_substr((string)$v, 0, $max) : '';
}
function int(mixed $v): int {
    return is_numeric($v) ? (int)max(-99999, min(99999, (float)$v)) : 0;
}
function ident(mixed $v): string {
    return is_string($v) && preg_match('/^[A-Za-z0-9]{1,24}$/', $v) ? $v : 'x' . bin2hex(random_bytes(6));
}
function rows(mixed $v, int $max): array {
    return is_array($v) ? array_slice(array_values($v), 0, $max) : [];
}
function at(mixed $v, string|int $k): mixed { return is_array($v) ? ($v[$k] ?? null) : null; }

// Everything stored about a hero goes through here, so a bad request cannot break anyone's page.
function hero(mixed $h): array {
    $portrait = at($h, 'portrait');
    $ok = is_string($portrait) && strlen($portrait) < 200000
        && preg_match('#^data:image/(png|jpe?g|webp|gif);base64,[A-Za-z0-9+/=]+$#', $portrait);
    $slots = [];
    for ($i = 0; $i < 12; $i++) {
        $s = at(at($h, 'slots'), $i);
        $slots[] = ['n' => str(at($s, 'n'), 80), 'brain' => int(at($s, 'brain')), 'brawn' => int(at($s, 'brawn'))];
    }
    $cur = fn(string $s) => at(at($h, 'cur'), $s) === null ? null : int(at(at($h, 'cur'), $s));
    return [
        'id' => ident(at($h, 'id')),
        'name' => str(at($h, 'name'), 40),
        'race' => str(at($h, 'race'), 80),
        'bg' => str(at($h, 'bg'), 80),
        'known' => str(at($h, 'known')),
        'portrait' => $ok ? $portrait : '',
        'base' => ['brain' => int(at(at($h, 'base'), 'brain')), 'brawn' => int(at(at($h, 'base'), 'brawn'))],
        'cur' => ['brain' => $cur('brain'), 'brawn' => $cur('brawn')],
        'wealth' => int(at($h, 'wealth')),
        'slots' => $slots,
        'pack' => array_map(fn($v) => str($v, 80), rows(at($h, 'pack'), 30)),
        'weapons' => array_map(fn($w) => [
            'id' => ident(at($w, 'id')), 'name' => str(at($w, 'name'), 60),
            'die' => in_array(at($w, 'die'), DICE, true) ? $w['die'] : '1d6', 'on' => (bool)at($w, 'on'),
        ], rows(at($h, 'weapons'), 20)),
        'items' => array_map(fn($i) => [
            'id' => ident(at($i, 'id')), 'name' => str(at($i, 'name'), 80),
            'type' => at($i, 'type') === 'single' ? 'single' : 'reusable',
            'now' => int(at($i, 'now')), 'max' => int(at($i, 'max')),
            'boons' => array_map(fn($b) => str($b, 80), rows(at($i, 'boons'), 8)),
        ], rows(at($h, 'items'), 20)),
        'knacks' => array_map(fn($i) => str(at(at($h, 'knacks'), $i), 80), [0, 1, 2]),
        'sq' => array_map(fn($e) => [
            'id' => ident(at($e, 'id')), 'k' => at($e, 'k') === 'quirk' ? 'quirk' : 'scar',
            't' => str(at($e, 't'), 80), 'x' => (bool)at($e, 'x'),
        ], rows(at($h, 'sq'), 20)),
        'notes' => str(at($h, 'notes'), 2000),
        'breath' => (bool)at($h, 'breath'),
    ];
}

// One change to a hero. A path step is a key, an index, or {"id": …} for an entry in a list.
function change(array &$node, array $path, string $op, mixed $v): void {
    $step = array_shift($path);
    if (is_array($step)) {
        $key = null;
        foreach ($node as $i => $entry) if (at($entry, 'id') === at($step, 'id')) { $key = $i; break; }
        if ($key === null) return;                       // someone else removed it
        if (!$path && $op === 'del') { array_splice($node, $key, 1); return; }
    } else {
        if (!is_string($step) && !is_int($step)) return;
        $key = $step;
        if (!array_key_exists($key, $node)) return;
    }
    if ($path) { if (is_array($node[$key])) change($node[$key], $path, $op, $v); return; }
    if ($op === 'set') $node[$key] = $v;
    elseif ($op === 'inc') $node[$key] = int($node[$key]) + int($v);
    elseif ($op === 'add' && is_array($node[$key])) $node[$key][] = $v;
}

// Taking the next revision locks this table's row, so its writes happen one at a time.
function bump(PDO $db, int $table): int {
    run($db, 'UPDATE bnb_table SET rev = rev + 1 WHERE id = ?', [$table]);
    return (int)run($db, 'SELECT rev FROM bnb_table WHERE id = ?', [$table])->fetchColumn();
}
function message(PDO $db, int $table, array $m, bool $private = false): void {
    $m['at'] = time();
    run($db, 'INSERT INTO bnb_msg (table_id, private, data) VALUES (?, ?, ?)', [$table, (int)$private, json_encode($m, JSON_UNESCAPED_UNICODE)]);
    // Keep the newest 1000 messages of each table.
    $old = run($db, 'SELECT id FROM bnb_msg WHERE table_id = ? ORDER BY id DESC LIMIT 1 OFFSET 1000', [$table])->fetchColumn();
    if ($old !== false) run($db, 'DELETE FROM bnb_msg WHERE table_id = ? AND id <= ?', [$table, $old]);
}
function load(PDO $db, int $table, string $id): array {
    $json = run($db, 'SELECT data FROM bnb_hero WHERE table_id = ? AND id = ? FOR UPDATE', [$table, $id])->fetchColumn();
    if ($json === false) refuse('That character is gone.', 404);
    return json_decode($json, true);
}
function store(PDO $db, int $table, array $h, int $rev): void {
    $json = json_encode($h, JSON_UNESCAPED_UNICODE);
    run($db, 'REPLACE INTO bnb_hero (table_id, id, rev, data) VALUES (?, ?, ?, ?)', [$table, $h['id'], $rev, $json]);
}

function dice(string $die): array {
    if ($die === '1') return [1];
    [$n, $sides] = array_map('intval', explode('d', $die));
    $out = [];
    for ($i = 0; $i < $n; $i++) $out[] = random_int(1, $sides);
    return $out;
}
// The server rolls, so a result cannot be made up on someone's phone.
function roll(PDO $db, int $table, array $in, bool $steward, string $by): array {
    $kind = $in['kind'] ?? '';
    if ($kind === 'd20') {
        $adv = in_array($in['adv'] ?? '', ['Advantage', 'Disadvantage'], true) ? $in['adv'] : '';
        $a = random_int(1, 20);
        $b = $adv ? random_int(1, 20) : null;
        $keep = $adv === 'Advantage' ? max($a, $b) : ($adv === 'Disadvantage' ? min($a, $b) : $a);
        $mod = 0; $label = '';
        $stat = $in['mod'] ?? '';
        if ($steward) $mod = int($in['smod'] ?? 0);
        elseif ($stat === 'brain' || $stat === 'brawn') {
            $h = load($db, $table, $by);
            $mod = $h['base'][$stat] + array_sum(array_column($h['slots'], $stat));
            $label = ucfirst($stat);
        }
        return ['label' => ($adv ?: 'd20') . ($label ? " · $label" : ''), 'dice' => $adv ? [$a, $b] : [$a],
                'keep' => $keep, 'd20' => true, 'mod' => $mod, 'total' => $keep + $mod,
                'hi' => $keep >= ($steward ? 20 : 19), 'lo' => $keep === 1];
    }
    if ($kind === 'damage') {
        $die = in_array($in['die'] ?? '', DICE, true) ? $in['die'] : refuse('Unknown die.');
        $twice = !empty($in['crit']);
        $rolls = dice($die);
        if ($twice) $rolls = array_merge($rolls, dice($die));
        return ['label' => str($in['label'] ?? 'Weapon', 60) . " damage · $die" . ($twice ? ' ×2 (crit)' : ''),
                'dice' => $rolls, 'mod' => 0, 'total' => array_sum($rolls)];
    }
    $n = in_array($in['n'] ?? 0, [4, 6, 8, 10, 12], true) ? $in['n'] : refuse('Unknown die.');
    $x = random_int(1, $n);
    return ['label' => "d$n", 'dice' => [$x], 'mod' => 0, 'total' => $x];
}

function handle(PDO $db, array $config, array $in): array {
    $do = $in['do'] ?? '';
    // Managing tables takes the Steward password. The owner can also use the database password.
    if ($do === 'tables' || $do === 'create' || $do === 'links' || $do === 'password') {
        install($db);
        $try = str($in['password'] ?? '');
        $owner = hash_equals((string)$config['db_pass'], $try);
        if (!$owner && !steward_password_matches($db, $try)) { sleep(2); refuse('That is not the Steward password.', 403); }
        if ($do === 'password') {
            if (!$owner) refuse('Only the database password can change this.', 403);
            $new = str($in['new'] ?? '');
            if (mb_strlen($new) < MIN_PASSWORD) refuse('Use at least ' . MIN_PASSWORD . ' characters.');
            if (hash_equals((string)$config['db_pass'], $new)) refuse('Pick something other than the database password.');
            run($db, "REPLACE INTO bnb_setting (name, value) VALUES ('steward_password', ?)", [password_hash($new, PASSWORD_DEFAULT)]);
            return ['ok' => true];
        }
        if ($do === 'create') {
            $name = trim(str($in['name'] ?? '', 60));
            if ($name === '') refuse('Give the table a name.');
            return add_table($db, $name);
        }
        if ($do === 'links') return new_links($db, int($in['table'] ?? 0)) ?? refuse('That table is gone.', 404);
        return ['owner' => $owner, 'tables' => run($db, 'SELECT id, name FROM bnb_table ORDER BY name, id')->fetchAll()];
    }

    $db->beginTransaction();
    $key = str($in['key'] ?? '', 64);
    $table = run($db, 'SELECT id, name, rev, player_key, steward_hash FROM bnb_table WHERE player_key = ? OR steward_hash = ?',
        [$key, hash('sha256', $key)])->fetch();
    if (!$table) refuse('That invite link no longer works.', 401);
    $tid = (int)$table['id'];
    $steward = hash_equals($table['steward_hash'], hash('sha256', $key));

    if ($do === 'sync') {
        $rev = (int)($in['rev'] ?? 0);
        $out = ['role' => $steward ? 'steward' : 'player', 'name' => $table['name'], 'rev' => (int)$table['rev']];
        if ($steward) $out['playerKey'] = $table['player_key'];
        if ($rev === (int)$table['rev']) return $out;
        $out['ids'] = run($db, 'SELECT id FROM bnb_hero WHERE table_id = ? ORDER BY id', [$tid])->fetchAll(PDO::FETCH_COLUMN);
        $out['heroes'] = array_map(fn($r) => json_decode($r['data'], true),
            run($db, 'SELECT data FROM bnb_hero WHERE table_id = ? AND rev > ?', [$tid, $rev])->fetchAll());
        $seen = (int)($in['msg'] ?? 0);
        $new = run($db, 'SELECT id, private, data FROM bnb_msg WHERE table_id = ? AND id > ?' . ($steward ? '' : ' AND private = 0')
            . ' ORDER BY id DESC LIMIT 200', [$tid, $seen])->fetchAll();
        $out['messages'] = array_map(
            fn($r) => ['id' => (int)$r['id'], 'priv' => (bool)$r['private']] + json_decode($r['data'], true),
            array_reverse($new));
        return $out;
    }

    $by = $steward && ($in['by'] ?? '') === 'steward' ? 'steward' : ident($in['by'] ?? null);
    $private = $steward && !empty($in['private']);
    $out = ['ok' => true];
    $rev = bump($db, $tid);
    switch ($do) {
        case 'say':
            $text = trim(str($in['text'] ?? '', 600));
            if ($text === '') break;
            if ($by !== 'steward') load($db, $tid, $by);
            message($db, $tid, ['k' => 'say', 'by' => $by, 't' => $text]);
            break;
        case 'roll':
            if ($by !== 'steward') load($db, $tid, $by);
            $r = roll($db, $tid, $in, $by === 'steward', $by);
            message($db, $tid, ['k' => 'roll', 'by' => $by, 'r' => $r], $private);
            $out['roll'] = $r;
            break;
        case 'note':
            if (!$steward) refuse('Steward only.', 403);
            message($db, $tid, ['k' => 'sys', 't' => str($in['text'] ?? '', 300)], $private);
            break;
        case 'add':
            if ((int)run($db, 'SELECT COUNT(*) FROM bnb_hero WHERE table_id = ?', [$tid])->fetchColumn() >= MAX_HEROES) refuse('The table is full.');
            $h = hero($in['hero'] ?? []);
            if (run($db, 'SELECT 1 FROM bnb_hero WHERE table_id = ? AND id = ?', [$tid, $h['id']])->fetchColumn()) break;
            store($db, $tid, $h, $rev);
            break;
        case 'edit':
            $h = load($db, $tid, ident($in['hero'] ?? null));
            $id = $h['id'];
            foreach (rows($in['ops'] ?? [], 200) as $op) {
                $path = rows(at($op, 'path'), 5);
                if (!$path || $path[0] === 'id') continue;
                change($h, $path, str(at($op, 'op'), 3), at($op, 'v'));
                $h = hero(['id' => $id] + $h);
            }
            store($db, $tid, $h, $rev);
            break;
        case 'remove':
            if (!$steward) refuse('Steward only.', 403);
            run($db, 'DELETE FROM bnb_hero WHERE table_id = ? AND id = ?', [$tid, ident($in['hero'] ?? null)]);
            break;
        case 'milestone':
            if (!$steward) refuse('Steward only.', 403);
            foreach (run($db, 'SELECT data FROM bnb_hero WHERE table_id = ? FOR UPDATE', [$tid])->fetchAll() as $row) {
                $h = json_decode($row['data'], true);
                $h['breath'] = false;
                foreach ($h['items'] as &$item) if ($item['type'] === 'reusable') $item['now'] = $item['max'];
                unset($item);
                store($db, $tid, $h, $rev);
            }
            message($db, $tid, ['k' => 'sys', 't' => 'Milestone. Reusable items have their charges back.']);
            break;
        default:
            refuse('Unknown request.');
    }
    return $out;
}

$db = null;
try {
    if ($_SERVER['REQUEST_METHOD'] !== 'POST') refuse('POST only.', 405);
    $raw = file_get_contents('php://input', false, null, 0, 600000);
    $in = json_decode((string)$raw, true, 12);
    if (!is_array($in)) refuse('Bad request.');
    if (!is_file(__DIR__ . '/config.php')) refuse('setup', 503);
    require __DIR__ . '/lib.php';
    $config = require __DIR__ . '/config.php';
    $db = db($config);
    $out = handle($db, $config, $in);
    if ($db->inTransaction()) $db->commit();
    echo json_encode($out, JSON_UNESCAPED_UNICODE);
} catch (Refused $e) {
    if ($db?->inTransaction()) $db->rollBack();
    http_response_code($e->getCode());
    echo json_encode(['error' => $e->getMessage()]);
} catch (PDOException $e) {
    if ($db?->inTransaction()) $db->rollBack();
    error_log('table room: ' . $e->getMessage());
    // 42S02 means the tables do not exist, so setup has not been run.
    $new = $e->getCode() === '42S02';
    http_response_code($new ? 401 : 500);
    echo json_encode(['error' => $new ? 'This table is not set up yet.' : 'The database did not answer.']);
} catch (Throwable $e) {
    if ($db?->inTransaction()) $db->rollBack();
    error_log('table room: ' . $e->getMessage());
    http_response_code(500);
    echo json_encode(['error' => 'Something went wrong on the server.']);
}
