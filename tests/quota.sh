#!/usr/bin/env bash
set -eu
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
export dir
php -r '
require "src/quota.php";
$d = getenv("dir");
function check($actual, $expected) {
    if ($actual !== $expected) {
        fwrite(STDERR, "Quota check expected $expected, got $actual\n");
        exit(1);
    }
}
for ($i=0; $i<6; $i++) check(reserveEnquiry($d,"a",100,7,8),200);
check(reserveEnquiry($d,"a",100,7,8),429);
check(reserveEnquiry($d,"b",100,7,8),200);
check(reserveEnquiry($d,"c",100,7,8),429);
check(reserveEnquiry($d,"a",3700,7,8),200);
check(reserveEnquiry($d,"b",3701,7,8),429);
check(reserveEnquiry($d,"b",86500,7,8),200);
file_put_contents("$d/events","broken");
check(reserveEnquiry($d,"b",86501,7,8),503);
'
seq 20 | xargs -P 8 -n 1 php -r '
require "src/quota.php";
$status = reserveEnquiry(getenv("dir")."/parallel",$argv[1],100,5,10);
if (file_put_contents(getenv("dir")."/result-".$argv[1], "$status\n") !== 4) exit(1);
'
# Collect results only after all concurrent workers have finished.
cat "$dir"/result-* > "$dir/results"
sort "$dir/results" | uniq -c
test "$(grep -cx 200 "$dir/results")" = 5
test "$(grep -cx 429 "$dir/results")" = 15

# Public responses must be indistinguishable. Never invoke a real mail transport.
for endpoint in send lift-quote; do
    for input in '{"website":"private-example"}' '{}' '{"name":[]}' '{"ts":"1"}'; do
        result=$(php -d error_log="$dir/private.log" -r '
            $_SERVER["REQUEST_METHOD"]="POST";
            $_POST=json_decode($argv[2],true);
            require "src/".$argv[1].".php";
        ' "$endpoint" "$input")
        test "$result" = '{"ok":false,"accepted":false}'
    done
done
grep -q 'honeypot' "$dir/private.log"
grep -q 'timing' "$dir/private.log"
if grep -q 'private-example' "$dir/private.log"; then exit 1; fi
test "$(php -r 'require "src/quota.php"; finishEnquiry(true);')" = '{"ok":true,"accepted":true}'
test "$(php -d error_log="$dir/private.log" -r 'require "src/quota.php"; finishEnquiry(false);')" = '{"ok":false,"accepted":false}'
