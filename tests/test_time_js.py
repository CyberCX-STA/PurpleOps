"""The browser converts between stored UTC and local time (static/scripts/time.js)."""
import json
import os
import shutil
import subprocess

import pytest

SCRIPT = os.path.join(os.path.dirname(__file__), "..", "static", "scripts", "time.js")


@pytest.mark.skipif(not shutil.which("node"), reason="node is not installed")
def test_conversion_uses_offset_of_the_converted_date():
    js = open(SCRIPT, encoding="utf-8").read() + """
    console.log(JSON.stringify([
        utcToLocal("2024-01-15T09:00"), utcToLocal("2024-07-15 09:00:00"),
        localToUtc("2024-01-15T20:00"), localToUtc("2024-07-15T19:00"),
        utcToLocal("None"), utcToLocal(""), localToUtc("")
    ]))
    """
    out = subprocess.run(
        ["node", "-e", js], env={**os.environ, "TZ": "Australia/Sydney"},
        capture_output=True, text=True, check=True,
    ).stdout

    assert json.loads(out) == [
        "2024-01-15T20:00", "2024-07-15T19:00",
        "2024-01-15T09:00", "2024-07-15T09:00",
        "", "", "",
    ]
