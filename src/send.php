<?php
// Safeline Electricals – enquiry form mailer. Receives the website form and emails it.
// Set TO below if enquiries should go to a different address.
const TO = 'safelineelectricals@gmail.com';

// --- Anti-abuse settings -------------------------------------------------
// Cloudflare Turnstile secret key. Do NOT put it in this file (the repo is on
// GitHub). Create turnstile-secret.php in the same folder on the server with:
//   <?php define('TURNSTILE_SECRET', '0x4AAA...');
// or set a TURNSTILE_SECRET environment variable. With neither, the Turnstile
// check is skipped and the form keeps working as before.
const TURNSTILE_STRICT = true;  // true = reject a failed/absent captcha outright.
                                 // false = deliver it, subject tagged [SPAM?].
const MIN_FILL_SECONDS = 3;      // faster than this = a script, not a person.
const MAX_PER_IP_HOUR  = 6;      // submissions allowed from one IP per hour.

header('Content-Type: application/json');
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); echo '{"ok":false}'; exit; }

$ip = $_SERVER['REMOTE_ADDR'] ?? '';
$ua = substr($_SERVER['HTTP_USER_AGENT'] ?? '', 0, 300);
$ok_quiet = function () { echo '{"ok":true}'; exit; };   // drop it, tell the sender nothing

// 1. Honeypot – a hidden field only a bot fills in.
if (!empty($_POST['website'])) { $ok_quiet(); }

// 2. Time trap – the form reports how long it was on screen.
$elapsed = isset($_POST['ts']) ? (int)$_POST['ts'] : -1;
if ($elapsed >= 0 && $elapsed < MIN_FILL_SECONDS * 1000) { $ok_quiet(); }

function f($k, $max = 1000) { return trim(substr(str_replace(["\r", "\n"], ' ', strip_tags($_POST[$k] ?? '')), 0, $max)); }
$name = f('name', 100); $phone = f('phone', 30); $service = f('service', 120);
if ($name === '' || $service === '' || strlen(preg_replace('/\D/', '', $phone)) < 10) { http_response_code(400); echo '{"ok":false}'; exit; }
$email = filter_var(f('email', 120), FILTER_VALIDATE_EMAIL) ?: '';

// 3. Rate limit per IP (counted only once a submission is well-formed).
if ($ip !== '') {
    $f = sys_get_temp_dir() . '/sl_rate_' . md5($ip);
    $hits = array_filter(array_map('intval', explode(',', @file_get_contents($f) ?: '')),
                         fn($t) => $t > time() - 3600);
    if (count($hits) >= MAX_PER_IP_HOUR) { $ok_quiet(); }
    $hits[] = time();
    @file_put_contents($f, implode(',', $hits), LOCK_EX);
}
$company = f('company', 120);
$message = trim(substr(strip_tags($_POST['message'] ?? ''), 0, 4000));

// 4. Cloudflare Turnstile.
@include __DIR__ . '/turnstile-secret.php';
$secret = defined('TURNSTILE_SECRET') ? TURNSTILE_SECRET : (getenv('TURNSTILE_SECRET') ?: '');
$captcha = 'off';                                   // off | pass | fail | error
if (TURNSTILE_STRICT && $secret === '') { http_response_code(503); echo '{"ok":false}'; exit; } if ($secret !== '') {
    $token = $_POST['cf-turnstile-response'] ?? '';
    if ($token === '') {
        $captcha = 'fail';
    } else {
        $post = http_build_query(['secret' => $secret, 'response' => $token, 'remoteip' => $ip]);
        $res = @file_get_contents('https://challenges.cloudflare.com/turnstile/v0/siteverify', false,
            stream_context_create(['http' => [
                'method' => 'POST', 'timeout' => 5, 'ignore_errors' => true,
                'header' => "Content-Type: application/x-www-form-urlencoded\r\n", 'content' => $post]]));
        if ($res === false) { $captcha = 'error'; }     // Cloudflare unreachable – let it through
        else { $captcha = (json_decode($res, true)['success'] ?? false) ? 'pass' : 'fail'; }
    }
    if (TURNSTILE_STRICT && $captcha !== 'pass') { http_response_code($captcha === 'error' ? 503 : 403); echo '{"ok":false}'; exit; }
}

// 5. Score the content. Sales pitches look nothing like a real enquiry.
$flags = [];
$haystack = strtolower("$name $company $message " . f('site', 200) . ' ' . f('source', 60));
$score = 0;
if (preg_match('~https?://|www\.|\b[a-z0-9-]+\.(com|net|io|ca|co\.uk|agency|dev|ai)\b~i', $haystack)) {
    $score += 2; $flags[] = 'contains a link';
}
$digits = preg_replace('/\D/', '', $phone);
$digits = preg_replace('/^(0|91)/', '', $digits);
if (strlen($digits) >= 10 && !preg_match('/^[6-9]/', $digits)) {
    $score += 2; $flags[] = 'phone is not an Indian mobile';
}
$pitch = ['no commitment', 'free preview', 'free audit', 'free trial', 'free consultation', 'book a call',
          'quick call', 'let me know if', 'interested?', 'we build', 'we specialise in', 'we specialize in',
          'we help businesses', 'our agency', 'our team can', 'web design', 'website design', 'mobile app',
          'seo services', 'rank higher', 'digital marketing', 'lead generation', 'saw your website',
          'came across your', 'i run ', 'dashboard', 'unsubscribe', 'partnership opportunity'];
$hits = 0;
foreach ($pitch as $p) { if (strpos($haystack, $p) !== false) { $hits++; } }
if ($hits >= 2) { $score += 2; $flags[] = "$hits sales phrases"; }
elseif ($hits === 1) { $score += 1; $flags[] = '1 sales phrase'; }
if ($captcha === 'fail') { $score += 2; $flags[] = 'captcha not passed'; }
$suspect = $score >= 2;

$body = "New website enquiry\n\n"
 . "Name: $name\nCompany: $company\nPhone: $phone\nEmail: $email\n"
 . "Service: $service\nSite location: " . f('site', 200) . "\nLoad (kVA): " . f('load', 30) . "\nNeeded by: " . f('timeline', 40) . "\nHeard via: " . f('source', 60) . "\n\nRequirement:\n" . $message . "\n\n"
 . "Page: " . f('page', 200) . "\nTime: " . date('d M Y, H:i') . "\n"
 . "IP: $ip\nBrowser: $ua\nCaptcha: $captcha\nFilled in: " . ($elapsed >= 0 ? round($elapsed / 1000) . 's' : 'n/a') . "\n"
 . ($suspect ? "\n--\nFlagged as a likely sales pitch (score $score): " . implode(', ', $flags) . "\n" : '');
$subject = ($suspect ? '[SPAM?] ' : '') . "Website enquiry: $service – $name";
$headers = "From: Safeline Website <no-reply@safelineelectricals.com>\r\n"
 . ($email && !$suspect ? "Reply-To: $email\r\n" : '')
 . 'X-Safeline-Score: ' . $score . "\r\n";
$ok = @mail(TO, $subject, $body, $headers);
echo json_encode(['ok' => (bool)$ok, 'accepted' => (bool)$ok]);
