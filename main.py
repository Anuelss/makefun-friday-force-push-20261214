"""Friday Force-Push Excuses entry.

Writes one tight line to /output/entry.txt (falling back to a local
output/entry.txt when /output is not writable, for local testing).
Pure Python stdlib only.
"""

import os

LINE = (
    "Sorry, I force-pushed main on Friday — my rollback plan was in the "
    "history I just rewrote, which, in hindsight, was load-bearing."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE

    candidates = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    last_error = None
    for path in candidates:
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(LINE + "\n")
            # Read back and verify exactly one line within the gate cap.
            with open(path, "r", encoding="utf-8") as handle:
                written = handle.read()
            assert written == LINE + "\n"
            assert len(written.strip().splitlines()) == 1
            assert 1 <= len(written.strip()) <= 200
            return
        except OSError as exc:  # pragma: no cover - local fallback path
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()
