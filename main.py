"""Write one AI-coworker one-liner to /output/entry.txt.

The competition gate requires UTF-8 text of 1 to 120 characters,
not only whitespace, on a single line, about working with an
AI coworker.
"""

from pathlib import Path

LINE = (
    "HR gave my AI coworker a swivel chair; "
    "the warm laptop now has better posture than me."
)


def validate(line: str) -> bytes:
    """Enforce the sealed gate locally and return the exact payload.

    Revised after the first run: validation is tightened (no edge
    whitespace, UTF-8 round-trip) and the file is written from one
    unified bytes payload, so the primary and fallback paths can
    never disagree about encoding or the trailing newline.
    """
    assert 1 <= len(line) <= 120, f"line length {len(line)} outside 1-120"
    assert line.strip(), "line must not be whitespace only"
    assert line == line.strip(), "line must not have edge whitespace"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    payload = (line + "\n").encode("utf-8")
    assert payload.decode("utf-8") == line + "\n"
    return payload


def main() -> None:
    payload = validate(LINE)

    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_bytes(payload)
        print(primary)
    except OSError:
        fallback = Path("./entry.txt")
        fallback.write_bytes(payload)
        print(fallback)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
