"""Apakah semua air sama? One-liner entry.

Writes one constant Indonesian line to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt). The line is constant, so two runs are
byte-identical. Gate: UTF-8 text, 1-140 characters, not only
whitespace, one line.

The line is the winner of six candidates scored 1-5 against every
criterion of the kit's judge rubric (see README.md): it answers the
question directly with a reason, and its punch is the price ladder
for the exact same H2O.
"""

import os

LINE = "Semua air sama, sampai kamu bayar: air keran gratis, air galon Rp20 ribu, air hotel Rp30 ribu segelas, padahal isinya tetap H2O."


def main():
    # Gate validation before writing anything.
    assert 1 <= len(LINE) <= 140, "line outside 1-140 chars"
    assert LINE.strip(), "line is only whitespace"
    assert "\n" not in LINE.strip(), "line must be one line"
    LINE.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    out_path = out_dir if out_dir.endswith(".txt") else os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    # Read-back check: the file on disk must be byte-exact, so a
    # silent truncation or encoding slip can never reach the judge.
    assert written == LINE + "\n", "read-back mismatch"


if __name__ == "__main__":
    main()
