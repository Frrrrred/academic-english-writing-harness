"""Read-only checks of whitespace counts and unique locked ranges in UTF-8 text."""
import argparse
from pathlib import Path


def read_lines(path):
    text = Path(path).read_bytes().decode("utf-8")
    if "\x00" in text or not text.removeprefix("\ufeff").strip():
        raise ValueError("Expected nonempty UTF-8 plain text")
    return text.splitlines(keepends=True)


def select(lines, first, last):
    a, b = int(first), int(last)
    if not 1 <= a <= b <= len(lines):
        raise ValueError(f"Invalid range {a}-{b} for {len(lines)} lines")
    return lines[a - 1:b]


def count(lines, label, limit):
    words = len("".join(lines).removeprefix("\ufeff").split())
    print(f"{label} words={words} limit={limit}")
    if limit is None:
        return True
    if limit < 0:
        raise ValueError("A word limit must be nonnegative")
    return words <= limit


def unchanged(draft, original, first, last):
    block = select(read_lines(original), first, last)
    if not "".join(block).removeprefix("\ufeff").strip():
        raise ValueError("Select a lock containing text")
    starts = (i for i, line in enumerate(draft) if line == block[0])
    hits = sum(draft[i:i + len(block)] == block for i in starts)
    print(f"lock {first}-{last} matches={hits}")
    return hits == 1


def check(args):
    lines = read_lines(args.draft)
    results = [count(lines, "file", args.limit)]
    for a, b, limit in args.span:
        results.append(count(select(lines, a, b), f"draft {a}-{b}", limit))
    for source, first, last in args.lock:
        results.append(unchanged(lines, source, first, last))
    return 0 if all(results) else 1


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("draft", help="plain text draft, lines numbered from 1")
    parser.add_argument("--limit", type=int, help="whole-file word limit")
    parser.add_argument("--span", action="append", default=[], nargs=3, type=int,
                        metavar=("FIRST", "LAST", "LIMIT"), help="inclusive draft lines")
    parser.add_argument("--lock", action="append", default=[], nargs=3,
                        metavar=("SOURCE", "FIRST", "LAST"),
                        help="inclusive source lines required exactly once, including line endings")
    args = parser.parse_args(argv)
    try:
        return check(args)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    raise SystemExit(main())
