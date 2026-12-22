<?php
// Rent a Boom Lift – quote request mailer for the rent-boom-lift pages. Emails the request to the office.
// Set TO below if boom lift enquiries should go to a different address.
const TO = 'safelineelectricals@gmail.com';
require_once __DIR__ . '/quota.php';
beginEnquiry();
function f($k, $max = 200) { return trim(substr(str_replace(["\r", "\n"], ' ', strip_tags($_POST[$k] ?? '')), 0, $max)); }
$name = f('name', 100); $phone = f('phone', 30); $area = f('area', 120);
if ($name === '' || $area === '' || strlen(preg_replace('/\D/', '', $phone)) < 10) { rejectEnquiry('validation'); }
$date = $_POST['date'] ?? '';
if ($date !== '') {
    $today = new DateTimeImmutable('today', new DateTimeZone('Asia/Kolkata'));
    if (!preg_match('/^(\d{4})-(\d{2})-(\d{2})$/D', $date, $parts)
        || !checkdate((int)$parts[2], (int)$parts[3], (int)$parts[1])
        || $date < $today->format('Y-m-d')) rejectEnquiry('validation');
}
$notes = $_POST['notes'] ?? '';
if (strlen($notes) > 2000 || !preg_match('//u', $notes) || strpos($notes, "\0") !== false) rejectEnquiry('validation');
$gclid = f('gclid', 150);
$body = "New boom lift quote request\n\n"
 . "Name: $name\nPhone: $phone\nCompany: " . f('company', 120) . "\n\n"
 . "Work: " . f('job', 120) . "\nHeight: " . f('height', 20) . "\nArea: $area\nSite: " . f('site') . "\n"
 . "Start date: " . $date . "\nDays: " . f('days', 5) . "\nEstimate shown: " . f('estimate', 60) . "\n\n"
 . "Notes:\n" . $notes . "\n\n"
 . "From Google Ads: " . ($gclid !== '' ? "yes (click id $gclid)" : "no / unknown") . "\nCampaign: " . f('campaign', 300) . "\n"
 . "Page: " . f('page') . "\nTime: " . date('d M Y, H:i') . "\n";
$headers = "From: Safeline Website <no-reply@safelineelectricals.com>\r\n";
enforceEnquiryQuota();
$ok = @mail(TO, "Boom lift quote: $area – $name", $body, $headers);
finishEnquiry($ok);
