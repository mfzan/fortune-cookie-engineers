"""Fortune Cookie Funnies for Engineers — one-line fortune entry.

Writes a single fortune-cookie message for a software engineer to
/output/entry.txt. The message is a fixed string: the program takes no
input, makes no network calls, and always writes the same bytes, so the
two grading runs are byte-identical.
"""

import os
from pathlib import Path

# New files default to 0644 so the grader (another user) can read them.
os.umask(0o022)

FORTUNE = (
    "You will meet a tall, dark stranger: "
    "he is the on-call engineer, and he is you at 3am."
)

MAX_CHARS = 120


def main() -> None:
    text = FORTUNE.strip()
    if not text:
        raise SystemExit("fortune is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("fortune must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"fortune is {len(text)} chars, over the {MAX_CHARS} limit"
        )

    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    # Files created by write_text already honour the umask, but set the
    # mode explicitly so the grader can always read the output. Never
    # chmod the /output directory itself: it is grader-owned.
    os.chmod(target, 0o644)

    written = target.read_text(encoding="utf-8")
    if written.strip() != text or len(written.strip()) > MAX_CHARS:
        raise SystemExit("verification of /output/entry.txt failed")
    print(f"wrote {len(text)}-char fortune to /output/entry.txt")


if __name__ == "__main__":
    main()
