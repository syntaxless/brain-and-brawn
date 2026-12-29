<?php
// First-run setup, one question per screen. It does nothing once config.php exists.
// Keep this file readable by old PHP, so it can say that PHP is too old.
header('Content-Type: text/html; charset=utf-8');
header('Cache-Control: no-store');
header('Referrer-Policy: no-referrer');
header('X-Robots-Tag: noindex, nofollow');
ini_set('display_errors', '0');

function e($s) { return htmlspecialchars((string)$s, ENT_QUOTES, 'UTF-8'); }
function tie($s) { return preg_replace('/(\S) +(\S{1,14})$/u', "\$1\u{00a0}\$2", $s); }
function p($s) { return '<p>' . e(tie($s)) . '</p>'; }
function page($title, $body) {
    echo '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
        . '<title>Table room setup</title><link rel="stylesheet" href="setup.css"></head><body><main>'
        . '<h1>' . e($title) . '</h1>' . $body . '</main></body></html>';
    exit;
}

$config = __DIR__ . '/config.php';
if (is_file($config)) {
    page('all set', p('This table is already set up.') . '<p><a class="button" href="./">Go to the table</a></p>'
        . '<p><a class="button alt" href="./#tables">Manage tables</a></p>');
}

// The things the server needs, checked before asking anything.
$local = in_array($_SERVER['REMOTE_ADDR'] ?? '', ['127.0.0.1', '::1'], true);
$secure = (!empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off') || $local;
$problems = [];
if (PHP_VERSION_ID < 80100) $problems[] = 'This site runs an old PHP. In the DreamHost panel, set the website to PHP 8.1 or newer.';
if (!extension_loaded('pdo_mysql')) $problems[] = 'PHP cannot talk to MySQL here. Choose a newer PHP version for the website.';
if (!is_writable(__DIR__)) $problems[] = 'PHP cannot save files in this folder. Ask your host to make the folder writable.';
if (!$secure) $problems[] = 'This page is not secure yet. Add the free certificate, then open the address with https in front.';
if ($problems) page('not quite yet', implode('', array_map('p', $problems)) . '<p><a class="button" href="setup.php">Check again</a></p>');

// name, title, help, input type, pattern
$steps = [
    ['table_name', 'name your table', 'Give your first game table a name. You can make more later.', 'text', '/^[^\x00-\x1f]{1,60}$/u'],
    ['steward_pass', 'a steward password', 'Make up a password for the people who run games. They use it to make tables. Use 8 or more characters.', 'password', '/^[^\x00-\x1f]{8,200}$/u'],
    ['db_host', 'the database address', 'Type the MySQL hostname you made. It often looks like mysql.yourdomain.com.', 'text', '/^[A-Za-z0-9.\-]{1,200}$/'],
    ['db_name', 'the database name', 'Type the name of the database you made.', 'text', '/^[A-Za-z0-9_\-]{1,64}$/'],
    ['db_user', 'the user name', 'Type the database user name. This is not your DreamHost sign-in.', 'text', '/^[^\x00-\x1f]{1,80}$/'],
    ['db_pass', 'the password', 'Type the password for that database user.', 'password', '/^[^\x00-\x1f]{1,200}$/'],
];

$values = [];
foreach ($steps as $s) {
    $v = isset($_POST[$s[0]]) && is_string($_POST[$s[0]]) ? $_POST[$s[0]] : null;
    if ($v !== null && $s[0] !== 'db_pass') $v = trim($v);
    $values[$s[0]] = $v;
}

function form($steps, $i, $values, $error) {
    $s = $steps[$i];
    $hidden = '';
    foreach ($steps as $j => $other) {
        if ($j !== $i && $values[$other[0]] !== null && $other[0] !== 'db_pass') {
            $hidden .= '<input type="hidden" name="' . $other[0] . '" value="' . e($values[$other[0]]) . '">';
        }
    }
    $value = $s[3] === 'password' ? '' : ($values[$s[0]] ?? '');
    page($s[1], '<div class="count">Step ' . ($i + 1) . ' of ' . count($steps) . '</div>'
        . ($error ? '<p class="error">' . e(tie($error)) . '</p>' : '') . p($s[2])
        . '<form method="post" action="setup.php">' . $hidden
        . '<input name="' . $s[0] . '" type="' . $s[3] . '" value="' . e($value) . '" required autofocus autocomplete="off" autocapitalize="none" spellcheck="false" aria-label="' . e($s[1]) . '">'
        . '<button>Next</button></form>');
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    if (!isset($_GET['start'])) {
        page('table room setup', p('Name your game table, choose a Steward password and answer four short questions about your database. Then you get your invite links.')
            . '<p><a class="button" href="setup.php?start=1">Start</a></p>');
    }
    form($steps, 0, $values, '');
}

// "fix" sends someone back to one question, keeping the other answers.
if (isset($_POST['fix'])) {
    foreach ($steps as $i => $s) if ($s[0] === $_POST['fix']) form($steps, $i, $values, '');
}
foreach ($steps as $i => $s) {
    if ($values[$s[0]] === null) form($steps, $i, $values, '');
    if (!preg_match($s[4], $values[$s[0]])) form($steps, $i, $values, 'That does not look right. Check it and type it again.');
}

require __DIR__ . '/lib.php';
if ($values['steward_pass'] === $values['db_pass']) {
    $values['steward_pass'] = null;
    form($steps, 1, $values, 'Choose a Steward password that differs from the database password.');
}
$mine = ['table_name' => 1, 'steward_pass' => 1];   // answers that do not go in config.php
try {
    $db = db(array_diff_key($values, $mine));
    install($db);
} catch (Throwable $err) {
    error_log('table room setup: ' . $err->getMessage());
    $code = (int)$err->getCode();
    if ($code === 1045) { $why = 'The database refused that user name or password.'; $bad = 'db_pass'; }
    elseif ($code === 1044 || $code === 1049) { $why = 'The database name was not found, or this user cannot open it.'; $bad = 'db_name'; }
    elseif ($code === 2002 || $code === 2005) { $why = 'Nothing answered at that address. A new hostname can take a few hours to start working.'; $bad = 'db_host'; }
    else { $why = 'The database did not accept the connection.'; $bad = 'db_host'; }
    $keep = '';
    foreach ($values as $k => $v) $keep .= '<input type="hidden" name="' . $k . '" value="' . e($v) . '">';
    $buttons = '';
    foreach ($steps as $s) $buttons .= '<button class="' . ($s[0] === $bad ? '' : 'alt') . '" name="fix" value="' . $s[0] . '">Change ' . e($s[1]) . '</button>';
    page('could not connect', p($why) . '<form method="post" action="setup.php">' . $keep . $buttons
        . '<button class="alt">Try again</button></form>');
}

// Save the answers. 'x' refuses to overwrite, so only one setup can ever win.
$file = @fopen($config, 'x');
if (!$file) page('not saved', p('The settings could not be saved. Reload this page.'));
fwrite($file, "<?php\nreturn " . var_export(array_diff_key($values, $mine), true) . ";\n");
fclose($file);
@chmod($config, 0600);

if (!is_file(__DIR__ . '/.htaccess')) {
    @file_put_contents(__DIR__ . '/.htaccess', "RewriteEngine On\nRewriteCond %{HTTPS} off\nRewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [R=301,L]\n"
        . "Options -Indexes\n<Files \"config.php\">\n  Require all denied\n</Files>\n<IfModule mod_headers.c>\n"
        . "  Header set X-Robots-Tag \"noindex, nofollow\"\n  Header set Referrer-Policy \"no-referrer\"\n  Header set X-Content-Type-Options \"nosniff\"\n</IfModule>\n");
}

// A password already in this database stays.
run($db, "INSERT IGNORE INTO bnb_setting (name, value) VALUES ('steward_password', ?)", [password_hash($values['steward_pass'], PASSWORD_DEFAULT)]);
$links = add_table($db, $values['table_name']);
$base = ($secure && !$local ? 'https://' : 'http://') . preg_replace('/[^A-Za-z0-9.\-:]/', '', $_SERVER['HTTP_HOST'] ?? '')
    . rtrim(str_replace('\\', '/', dirname($_SERVER['SCRIPT_NAME'])), '/') . '/';
$box = function ($label, $url) {
    return '<label>' . e($label) . '<textarea readonly rows="3">' . e($url) . '</textarea></label>';
};
page('you are ready', p('Save both links now. The Steward link is not shown again.')
    . $box('For your players', $base . '#join=' . $links['player'])
    . $box('For you, the Steward', $base . '#join=' . $links['steward'])
    . p('Press and hold a link to copy it. On a computer, click it and copy.')
    . '<p><a class="button" href="./#join=' . $links['steward'] . '">Open the table</a></p>');
