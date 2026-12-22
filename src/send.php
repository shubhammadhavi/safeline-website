<?php
// Safeline Electricals – enquiry form mailer. Receives the website form and emails it.
// Set TO below if enquiries should go to a different address.
const TO = 'safelineelectricals@gmail.com';

// --- Anti-abuse settings -------------------------------------------------
// Cloudflare Turnstile secret key. Do NOT put it in this file (the repo is on
// GitHub). Create turnstile-secret.php in the same folder on the server with:
//   <?php define('TURNSTILE_SECRET', '0x4AAA...');
// or set a TURNSTILE_SECRET environment variable. With neither, the Turnstile
// strict check rejects the enquiry.
const TURNSTILE_STRICT = true;  // true = reject a failed/absent captcha outright.
                                 // false = deliver it, subject tagged [SPAM?].
const MIN_FILL_SECONDS = 3;      // faster than this = a script, not a person.
require_once __DIR__ . '/quota.php';
beginEnquiry();
$ip = $_SERVER['REMOTE_ADDR'] ?? '';
$ua = substr($_SERVER['HTTP_USER_AGENT'] ?? '', 0, 300);

// 2. Time trap – the form reports how long it was on screen.
$elapsed = isset($_POST['ts']) ? (int)$_POST['ts'] : -1;
if ($elapsed >= 0 && $elapsed < MIN_FILL_SECONDS * 1000) { rejectEnquiry('timing'); }

function f($k, $max = 1000) { return trim(substr(str_replace(["\r", "\n"], ' ', strip_tags($_POST[$k] ?? '')), 0, $max)); }
$name = f('name', 100); $phone = f('phone', 30); $service = f('service', 120);
if ($name === '' || $service === '' || strlen(preg_replace('/\D/', '', $phone)) < 10) { rejectEnquiry('validation'); }
$email = $_POST['email'] ?? '';
if ($email !== '' && !filter_var($email, FILTER_VALIDATE_EMAIL)) rejectEnquiry('validation');

$company = f('company', 120);
$isQuote = isset($_POST['quotation']);
if ($isQuote) {
    $ref = $_POST['quotation'];
    $message = trim($_POST['message'] ?? '');
    if (!preg_match('/^SE-[A-F0-9]{8}$/D', $ref) || !preg_match('/^[0-3]$/D', $_POST['file_count'] ?? '')
        || $email === '' || $company === '' || $message === '' || strlen($message) > 24000
        || $elapsed < MIN_FILL_SECONDS * 1000) rejectEnquiry('quotation_fields');
} else {
    if ($_FILES) rejectEnquiry('unexpected_files');
    $message = $_POST['message'] ?? '';
    if (strlen($message) > 4000 || !preg_match('//u', $message) || strpos($message, "\0") !== false) {
        rejectEnquiry('validation');
    }
}

// 4. Cloudflare Turnstile.
@include __DIR__ . '/turnstile-secret.php';
$secret = defined('TURNSTILE_SECRET') ? TURNSTILE_SECRET : (getenv('TURNSTILE_SECRET') ?: '');
$captcha = 'off';                                   // off | pass | fail | error
if (TURNSTILE_STRICT && $secret === '') { rejectEnquiry('configuration'); }
if ($secret !== '') {
    $token = $_POST['cf-turnstile-response'] ?? '';
    if ($token === '') {
        $captcha = 'fail';
    } else {
        $post = http_build_query(['secret' => $secret, 'response' => $token, 'remoteip' => $ip]);
        $res = @file_get_contents('https://challenges.cloudflare.com/turnstile/v0/siteverify', false,
            stream_context_create(['http' => [
                'method' => 'POST', 'timeout' => 5, 'ignore_errors' => true,
                'header' => "Content-Type: application/x-www-form-urlencoded\r\n", 'content' => $post]]));
        if ($res === false) { $captcha = 'error'; }     // Cloudflare unreachable
        else { $captcha = (json_decode($res, true)['success'] ?? false) ? 'pass' : 'fail'; }
    }
    if (TURNSTILE_STRICT && $captcha !== 'pass') { rejectEnquiry($captcha === 'error' ? 'verification_unavailable' : 'verification_failed'); }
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
enforceEnquiryQuota();
// Quote documents stay in PHP's temporary upload storage for this request only.
// Use server-determined types and filenames, never user values in MIME headers.
function quoteDocuments($count) {
    $uploads = $_FILES['documents'] ?? [];
    $errors = $uploads['error'] ?? [];
    if (!is_array($errors) || count($errors) !== $count || $count > 3) rejectEnquiry('attachment_count');
    $types = ['application/pdf' => 'pdf', 'image/jpeg' => 'jpg', 'image/png' => 'png'];
    $remaining = 3000000;
    $parts = [];
    for ($i = 0; $i < $count; $i++) {
        $tmp = $uploads['tmp_name'][$i] ?? '';
        if (($errors[$i] ?? null) !== UPLOAD_ERR_OK || !is_string($tmp) || !is_uploaded_file($tmp)) {
            rejectEnquiry('attachment_upload');
        }
        $size = filesize($tmp);
        if (!$size || $size > $remaining) rejectEnquiry('attachment_size');
        $remaining -= $size;
        $type = (new finfo(FILEINFO_MIME_TYPE))->file($tmp);
        if (!isset($types[$type])) rejectEnquiry('attachment_type');
        $bytes = file_get_contents($tmp);
        if ($bytes === false || strlen($bytes) !== $size) rejectEnquiry('attachment_read');
        if ($type === 'application/pdf') {
            if (substr($bytes, 0, 5) !== '%PDF-' || strpos(substr($bytes, -1024), '%%EOF') === false) {
                rejectEnquiry('attachment_pdf');
            }
        } elseif ((@getimagesize($tmp)['mime'] ?? '') !== $type) {
            rejectEnquiry('attachment_image');
        }
        $file = 'document-' . ($i + 1) . '.' . $types[$type];
        $parts[] = "Content-Type: $type\r\nContent-Disposition: attachment; filename=\"$file\"\r\n"
            . "Content-Transfer-Encoding: base64\r\n\r\n" . chunk_split(base64_encode($bytes));
    }
    return $parts;
}

if ($isQuote) {
    $parts = quoteDocuments((int)$_POST['file_count']);
    $boundary = 'safeline_' . bin2hex(random_bytes(16));
    $headers .= "MIME-Version: 1.0\r\nContent-Type: multipart/mixed; boundary=\"$boundary\"\r\n";
    $body = "--$boundary\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n"
        . chunk_split(base64_encode("Reference: $ref\n" . $body));
    foreach ($parts as $part) $body .= "--$boundary\r\n" . $part;
    $body .= "--$boundary--\r\n";
}

$ok = @mail(TO, $subject, $body, $headers);
finishEnquiry($ok);
