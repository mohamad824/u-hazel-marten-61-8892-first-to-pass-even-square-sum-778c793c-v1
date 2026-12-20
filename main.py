#!/usr/bin/env python3
"""Sum of squares of the even integers in the single input file.

Reads the only ``<id>.in`` file from the input directory (``/input`` unless
``MAKEFUN_INPUT_DIR`` overrides it, which only local tests use) and writes the
answer plus a newline to ``<id>.out`` in the output directory (``/output``
unless ``MAKEFUN_OUTPUT_DIR`` overrides it).

Speed: the input can hold 500,000 integers of up to 1,000 digits each.  Only
the last decimal digit decides parity, and ASCII digit bytes share the parity
of the digit itself ('0' is 48), so odd tokens are skipped with a single byte
test and ``int()`` runs only on even tokens.  Squares use exact big-integer
arithmetic, so 1,000-digit values and negatives are handled precisely.
"""

import os
import sys


def solve(data):
    total = 0
    parse = int                      # local binding: hot loop, up to 500k tokens
    for token in data.split():
        if token[-1] & 1:            # odd last digit -> odd number, skip
            continue
        value = parse(token)
        total += value * value
    return total


def main():
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(name for name in os.listdir(in_dir) if name.endswith(".in"))
    if not names:
        names = sorted(os.listdir(in_dir))
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    answer = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as fh:
        fh.write(str(answer).encode("ascii") + b"\n")


if __name__ == "__main__":
    main()
