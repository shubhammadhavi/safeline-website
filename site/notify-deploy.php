<?php
// Safeline Electricals – internal deploy notification mailer (no frontend UI).
const TO = 'safelineelectricals@gmail.com';
const TOKEN_SHA256 = '5161c3591d5c969f873ee794ebda283b604e527358eca5d8ecbc33462fb00fc3';

header('Content-Type: application/json');
if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    echo '{"ok":false}';
    exit;
}

$token = $_SERVER['HTTP_X_DEPLOY_TOKEN'] ?? '';
if ($token === '' || !hash_equals(TOKEN_SHA256, hash('sha256', $token))) {
    http_response_code(403);
    echo '{"ok":false}';
    exit;
}

$raw = file_get_contents('php://input');
$data = json_decode($raw, true);
$subject = trim(str_replace(["\r", "\n"], ' ', strip_tags($data['subject'] ?? 'Safeline website updated')));
$summary = trim(strip_tags($data['summary'] ?? ''));

if ($summary === '') {
    http_response_code(400);
    echo '{"ok":false}';
    exit;
}

$headers = "From: Safeline Website <no-reply@safelineelectricals.com>\r\nContent-Type: text/plain; charset=UTF-8\r\n";
$ok = @mail(TO, $subject, $summary, $headers);
echo json_encode(['ok' => (bool)$ok]);
