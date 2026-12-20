<?php
// One shared local ledger for both public mailers. Count attempts, even if mail() fails.
function reserveEnquiry($dir, $ip, $now, $hour, $day) {
    if (!is_dir($dir) && !@mkdir($dir, 0700) && !is_dir($dir)) return 503;
    if (is_link($dir) || (fileperms($dir) & 0077)) return 503;
    $lock = @fopen("$dir/lock", 'c');
    if (!$lock) return 503;
    try {
        if (!flock($lock, LOCK_EX)) return 503;
        $file = "$dir/events";
        $rows = is_file($file) ? json_decode(@file_get_contents($file), true) : [];
        if (!is_array($rows)) return 503;
        $keep = [];
        $recent = $local = 0;
        $key = hash('sha256', $ip);
        foreach ($rows as $row) {
            if (!is_int($row[0] ?? null) || !is_string($row[1] ?? null)) return 503;
            if ($row[0] <= $now - 86400) continue;
            $keep[] = $row;
            if ($row[0] > $now - 3600) {
                ++$recent;
                if ($row[1] === $key) ++$local;
            }
        }
        if ($local >= 6 || $recent >= $hour || count($keep) >= $day) return 429;
        $keep[] = [$now, $key];
        $data = json_encode($keep);
        if (!$data || @file_put_contents("$file.tmp", $data) !== strlen($data)
            || !@rename("$file.tmp", $file)) return 503;
        return 200;
    } finally {
        fclose($lock);
    }
}

function enforceEnquiryQuota() {
    $dir = sys_get_temp_dir() . '/safeline-' . hash('sha256', __DIR__);
    $status = reserveEnquiry($dir, $_SERVER['REMOTE_ADDR'] ?? '', time(),
        max(1, (int)(getenv('ENQUIRIES_PER_HOUR') ?: 30)),
        max(1, (int)(getenv('ENQUIRIES_PER_DAY') ?: 150)));
    if ($status !== 200) {
        if ($status === 503) error_log('Safeline enquiry quota unavailable');
        http_response_code($status);
        exit('{"ok":false,"accepted":false}');
    }
}
