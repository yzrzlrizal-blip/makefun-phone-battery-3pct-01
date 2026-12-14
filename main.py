"""Three percent left, and the battery has opinions about your day.

Its verdict is committed in entry.txt. Running this file prints the
verdict; with MAKEFUN_OUTPUT_DIR set, the grader folder receives the
same bytes, so the judged line matches the repository exactly.
"""

import os
import sys
from pathlib import Path

# Gate: 200 characters, and the brief caps the verdict at 25 words.
BATTERY_CHAR_CAP = 200
BATTERY_WORD_CAP = 25
BATTERY_FILE = "entry.txt"


def battery_bytes() -> bytes:
    """Read the battery's verdict from beside this script."""
    battery_home = Path(__file__).resolve().parent
    return (battery_home / BATTERY_FILE).read_bytes()


def battery_checked(raw_bytes: bytes) -> str:
    """Check the verdict against both the char and word caps."""
    verdict = raw_bytes.decode("utf-8")
    if verdict.strip() == "":
        raise ValueError("battery verdict file is empty")
    if len(verdict) > BATTERY_CHAR_CAP:
        raise ValueError(f"verdict runs {len(verdict)} chars")
    if len(verdict.split()) > BATTERY_WORD_CAP:
        raise ValueError("verdict uses more than 25 words")
    return verdict


def battery_deliver(raw_bytes: bytes) -> None:
    """Write the untouched verdict into the output folder if named."""
    judge_output = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if judge_output:
        final_rest = Path(judge_output) / BATTERY_FILE
        final_rest.parent.mkdir(parents=True, exist_ok=True)
        final_rest.write_bytes(raw_bytes)


def battery_main() -> int:
    """Validate, deliver, and speak the battery's last words."""
    payload = battery_bytes()
    verdict = battery_checked(payload)
    battery_deliver(payload)
    # Display newline only; the dying verdict itself stays verbatim.
    sys.stdout.write(verdict.rstrip("\n") + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(battery_main())
