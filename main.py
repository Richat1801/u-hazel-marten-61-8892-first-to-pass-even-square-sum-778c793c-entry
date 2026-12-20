"""Sum of squares of the even integers on one input line.

Reads the single file in the input directory (MAKEFUN_INPUT_DIR, else
/input), which holds one line of space-separated integers, and writes the
exact sum of squares of the even ones (negatives included, 0 if none)
plus a line feed to <same-id>.out in the output directory
(MAKEFUN_OUTPUT_DIR, else /output).
"""

import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    if not names:
        names = os.listdir(in_dir)
    name = sorted(names)[0]
    stem = name[:-3] if name.endswith(".in") else os.path.splitext(name)[0]

    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()

    # Parity comes from the last decimal digit, so odd integers -- however
    # many digits they carry -- are never parsed at all. ASCII '0' is 48
    # (even), so a digit byte's own parity is the digit's parity.
    # Repeated values are common in large inputs, so memoise each even
    # token's square; the token bytes themselves are the cache key, which
    # also makes -x and x distinct keys with equal squares (both correct).
    total = 0
    squares = {}
    get = squares.get
    for tok in data.split():
        if tok[-1] & 1 == 0:
            sq = get(tok)
            if sq is None:
                x = int(tok)
                sq = x * x
                squares[tok] = sq
            total += sq

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "wb") as fh:
        fh.write(str(total).encode() + b"\n")


if __name__ == "__main__":
    main()
