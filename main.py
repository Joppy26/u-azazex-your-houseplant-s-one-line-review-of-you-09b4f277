#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You - make.fun bounty
u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277.

A deterministic program (Python 3.13, standard library only) that writes the
one-line review to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

No randomness, no wall clock, no network: two runs write identical bytes.
"""
import os

ENTRY = ("Annual review: waters me on a schedule only he understands, keeps "
         "me in 'bright indirect light' (a dark corner), and calls my brown "
         "tips 'character.' I am, frankly, carrying this apartment.")


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(outdir, "entry.txt")
    os.makedirs(outdir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY.encode('utf-8'))} bytes, "
          f"{len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
