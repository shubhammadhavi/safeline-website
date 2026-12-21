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

# Exercise the quote mailer with an ephemeral PHP server on loopback. Its copy
# cannot contact Turnstile or mail users. Assert the entire MIME payload instead.
mkdir "$dir/quote"
cp src/quota.php "$dir/quote/"
python3 - "$dir/quote" <<'PY'
from pathlib import Path
import sys
directory = Path(sys.argv[1])
text = Path('src/send.php').read_text()
start = text.index("        $res = @file_get_contents(")
end = text.index("        if ($res === false)", start)
text = text[:start] + """        $res = json_encode(['success' => $token === 'fixture']);
""" + text[end:]
text = text.replace('@mail(TO, $subject, $body, $headers)', """(file_put_contents(__DIR__ . '/capture', $headers . "\\r\\n" . $body) !== false)""")
assert 'mail(' not in text and 'https://challenges.cloudflare.com' not in text
(directory/'send.php').write_text(text)
(directory/'sample.pdf').write_bytes(b'%PDF-1.4\n%%EOF\n')
PY
port=$(python3 -c 'import socket; s=socket.socket(); s.bind(("127.0.0.1",0)); print(s.getsockname()[1])')
TURNSTILE_SECRET=fixture php -d disable_functions=mail -d allow_url_fopen=0 -S "127.0.0.1:$port" -t "$dir/quote" >"$dir/test-server.log" 2>&1 &
pid=$!
trap 'kill "$pid" 2>/dev/null || true; rm -rf "$dir"' EXIT
sleep 1
quote() {
    curl --silent --show-error --max-time 5 --noproxy '*' -F name=Fixture -F phone=9999999999 \
      -F email=fixture@example.com -F company=Test -F 'service=Product quotation' -F ts=6000 \
      -F quotation=SE-1234ABCD -F 'message=22 kV RMU' -F cf-turnstile-response=fixture \
      "$@" "http://127.0.0.1:$port/send.php"
}
test "$(quote -F file_count=1)" = '{"ok":false,"accepted":false}'
test "$(quote -F file_count=1 -F "documents[]=@$dir/quote/send.php;filename=fake.pdf")" = '{"ok":false,"accepted":false}'
test ! -f "$dir/quote/capture"
test "$(quote -F file_count=0)" = '{"ok":true,"accepted":true}'
test "$(quote -F file_count=1 -F "documents[]=@$dir/quote/sample.pdf")" = '{"ok":true,"accepted":true}'
python3 - "$dir/quote" <<'PY'
from email import policy, message_from_bytes
from pathlib import Path
import sys
folder = Path(sys.argv[1])
msg = message_from_bytes((folder/'capture').read_bytes(),policy=policy.default)
assert 'SE-1234ABCD' in msg.get_body().get_content()
assert '22 kV RMU' in msg.get_body().get_content()
part, = msg.iter_attachments()
assert part.get_content_type() == 'application/pdf'
assert part.get_payload(decode=True) == (folder/'sample.pdf').read_bytes()
PY
