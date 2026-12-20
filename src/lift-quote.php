<?php
// Rent a Boom Lift – quote request mailer for the rent-boom-lift pages. Emails the request to the office.
// Set TO below if boom lift enquiries should go to a different address.
const TO = 'safelineelectricals@gmail.com';
header('Content-Type: application/json');
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); echo '{"ok":false}'; exit; }
if (!empty($_POST['website'])) { echo '{"ok":true}'; exit; } // spam bot honeypot
function f($k, $max = 200) { return trim(substr(str_replace(["\r", "\n"], ' ', strip_tags($_POST[$k] ?? '')), 0, $max)); }
$name = f('name', 100); $phone = f('phone', 30); $area = f('area', 120);
if ($name === '' || $area === '' || strlen(preg_replace('/\D/', '', $phone)) < 10) { http_response_code(400); echo '{"ok":false}'; exit; }
$gclid = f('gclid', 150);
$body = "New boom lift quote request\n\n"
 . "Name: $name\nPhone: $phone\nCompany: " . f('company', 120) . "\n\n"
 . "Work: " . f('job', 120) . "\nHeight: " . f('height', 20) . "\nArea: $area\nSite: " . f('site') . "\n"
 . "Start date: " . f('date', 20) . "\nDays: " . f('days', 5) . "\nEstimate shown: " . f('estimate', 60) . "\n\n"
 . "Notes:\n" . trim(substr(strip_tags($_POST['notes'] ?? ''), 0, 2000)) . "\n\n"
 . "From Google Ads: " . ($gclid !== '' ? "yes (click id $gclid)" : "no / unknown") . "\nCampaign: " . f('campaign', 300) . "\n"
 . "Page: " . f('page') . "\nTime: " . date('d M Y, H:i') . "\n";
$headers = "From: Safeline Website <no-reply@safelineelectricals.com>\r\n";
require_once __DIR__ . '/quota.php';
enforceEnquiryQuota();
$ok = @mail(TO, "Boom lift quote: $area – $name", $body, $headers);
echo json_encode(['ok' => (bool)$ok, 'accepted' => (bool)$ok]);
