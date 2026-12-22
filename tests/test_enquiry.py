"""Exercise the PHP handlers offline with mail and Turnstile replaced in a temporary copy."""

import json
import shutil
import subprocess
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import pytest

PHP = shutil.which("php")
pytestmark = pytest.mark.skipif(not PHP, reason="PHP CLI required")
SRC = Path(__file__).resolve().parents[1] / "src"


@pytest.fixture
def submit(tmp_path):
    shutil.copy(SRC / "quota.php", tmp_path)
    for script in ("send.php", "lift-quote.php"):
        code = (SRC / script).read_text()
        code = code.replace("@mail(", "mockMail(").replace("@file_get_contents('https:", "mockVerify('https:")
        (tmp_path / script).write_text(code)
    runner = """
    function mockVerify(...$args) { return '{"success":true}'; }
    function mockMail($to, $subject, $body, $headers) {
        file_put_contents('captured', $body);
        return true;
    }
    $_SERVER['REQUEST_METHOD'] = 'POST';
    $_POST = json_decode(stream_get_contents(STDIN), true);
    require $argv[1];
    """

    def post(ok, endpoint="send.php", **fields):
        data = {"name": "Test", "service": "Test", "area": "Test", "phone": "9999999999",
                "ts": "5000", "cf-turnstile-response": "test", **fields}
        capture = tmp_path / "captured"
        capture.unlink(missing_ok=True)
        result = subprocess.run(
            [PHP, "-d", "disable_functions=mail", "-d", "allow_url_fopen=0", "-r", runner, endpoint],
            cwd=tmp_path, input=json.dumps(data), text=True, capture_output=True, check=True,
            env={"TURNSTILE_SECRET": "test"},
        )
        assert json.loads(result.stdout) == {"ok": ok, "accepted": ok}, result.stderr
        assert capture.exists() == ok
        return capture.read_text() if ok else ""

    return post


def test_message_and_email(submit):
    exact = "क" * 1332 + "🙂"
    submit(False, message=exact + "a")
    submit(False, message="a" * 4001)
    for email in ("bad", "a@b", "a..b@example.org", "a@example.org\nBcc: x@example.org"):
        submit(False, email=email)
    submit(True, message="", email="")
    assert exact in submit(True, message=exact, email="a+b@example.co.in")
    assert "Load <10 kW" in submit(True, message="Load <10 kW")


def test_quotation(submit):
    quote = dict(company="Test", quotation="SE-1234ABCD", file_count="0", message="🙂" * 6000)
    submit(False, **quote)
    submit(True, **quote, email="test@example.org")
    quote["message"] += "a"
    submit(False, **quote, email="test@example.org")


def test_rental(submit):
    today = datetime.now(ZoneInfo("Asia/Kolkata")).date()
    for value in ("2020-01-01", "2099-02-29", "2099-13-01", "2099-1-1", "tomorrow",
                  str(today - timedelta(days=1))):
        submit(False, "lift-quote.php", date=value)
    submit(False, "lift-quote.php", notes="🙂" * 501)
    for value in ("", str(today), str(today + timedelta(days=1))):
        submit(True, "lift-quote.php", date=value, notes="🙂" * 500)
