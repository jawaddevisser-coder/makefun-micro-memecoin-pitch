"""One-Line Memecoin Pitch entry.

Writes a single original memecoin pitch line to the output file.
Standard library only.

Output contract:
- The output file is named ``entry.txt`` and holds exactly one line of
  plain text followed by a single trailing newline (no CR characters).
- The first writable candidate wins, in this order:
  1. ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (when the env var is set),
  2. ``/output/entry.txt``,
  3. ``entry.txt`` next to this script.
- A failed candidate (missing directory, read-only location, permission
  denied) is skipped silently; only if every candidate fails does the
  program exit non-zero, re-raising the last OSError.
"""

import os

LINE = (
    "UNPAIRED ($SOCK): the only coin backed by the world's lost socks "
    "- every token redeems for exactly one sock, and no sock has ever "
    "found its pair."
)


def resolve_output_path():
    """Return the ordered list of candidate entry.txt paths to try."""
    candidates = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        candidates.append(os.path.join(output_dir, "entry.txt"))
    candidates.append("/output/entry.txt")
    candidates.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"))
    return candidates


def normalize_text(line):
    """Return the line normalized to one trailing newline, no CRs.

    Raises ValueError if the line is empty or whitespace-only.
    """
    cleaned = line.replace("\r\n", "\n").replace("\r", "\n").rstrip("\n")
    if not cleaned.strip():
        raise ValueError("pitch line must not be empty")
    return cleaned + "\n"


def main():
    text = normalize_text(LINE)
    candidates = resolve_output_path()

    last_error = None
    for path in candidates:
        try:
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            return
        except OSError as exc:
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()
