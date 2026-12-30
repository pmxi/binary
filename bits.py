#!/usr/bin/env python3
"""Compile a text file of 0s and 1s into a file of those exact bits.

Usage: ./bits.py input.bits output

Whitespace is ignored. Comments are // to end of line, or /* ... */.
"""
import os
import re
import sys

# A block comment, a line comment, whitespace, or any other single character.
TOKEN = re.compile(r"/\*.*?\*/|//[^\n]*|\s+|.", re.DOTALL)


def compile_bits(source):
    bits = ""
    for match in TOKEN.finditer(source):
        token = match.group()
        if token in ("0", "1"):
            bits += token
        elif token.isspace() or token.startswith(("//", "/*")):
            continue
        else:
            line = source.count("\n", 0, match.start()) + 1
            if source.startswith("/*", match.start()):
                raise ValueError(f"line {line}: /* comment is never closed")
            raise ValueError(f"line {line}: unexpected character {token!r}")

    if len(bits) % 8:
        raise ValueError(f"got {len(bits)} bits, which is not a multiple of 8")
    return bytes(int(bits[i:i + 8], 2) for i in range(0, len(bits), 8))


def main():
    if len(sys.argv) != 3:
        sys.exit("usage: ./bits.py input.bits output")
    source_path, output_path = sys.argv[1:]
    try:
        with open(source_path, encoding="utf-8") as f:
            data = compile_bits(f.read())
        if os.path.exists(output_path) and os.path.samefile(source_path, output_path):
            raise ValueError("input and output are the same file")
        with open(output_path, "wb") as f:
            f.write(data)
    except (OSError, ValueError) as error:
        sys.exit(f"error: {error}")
    print(f"wrote {len(data)} bytes to {output_path}")


if __name__ == "__main__":
    main()
