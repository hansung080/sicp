#!/usr/bin/env python3
from __future__ import annotations

import sys
import unicodedata
from enum import Enum, auto
from pathlib import Path

# Unicode Code Point Ranges
#
#   Unicode code point:        U+0000–U+10FFFF
#   Surrogate code point:      U+D800–U+DFFF
#   High-surrogate code point: U+D800–U+DBFF
#   Low-surrogate code point:  U+DC00–U+DFFF
#   Unicode scalar value:      U+0000–U+10FFFF excluding U+D800–U+DFFF (i.e. U+0000–U+D7FF and U+E000–U+10FFFF)
#
# Rust `String` and Python `str`
#
#   Rust `String` stores valid UTF-8, which can encode only Unicode scalar values, excluding surrogate code points.
#   Python `str` is a sequence of Unicode code points, including surrogate code points.
#
MIN_CODE = 0x0
MAX_CODE = 0x10ffff
MIN_SURROGATE_CODE = 0xd800
MAX_SURROGATE_CODE = 0xdfff


def print_usage() -> None:
    filename = Path(__file__).name
    usage = f"""\
Usage:
  ./{filename} [<mode>] <arguments>...

Modes:
  [<chars>...] [<codes>...] [<names>...]
    Search for Unicode info exactly matching <chars>, <codes>, or <names>.
    <chars> must be Unicode characters.
    <codes> can be specified as binary (0b...), octal (0o...), decimal, or hexadecimal (0x...),
    ranging from 0x0 to 0x10ffff, including surrogates (0xd800–0xdfff).
    <names> can be specified as uppercase or lowercase.
    e.g. ./{filename} Ͱ 0x370 'GREEK CAPITAL LETTER HETA'
         ./{filename} Ͱ 880 'greek capital letter heta'
    
  -code <code-start> <code-end>
    Search for Unicode info within the range from <code-start> to <code-end>.
    A single dash (-) in <code-start> denotes the minimum Unicode code point (0x0),
    and a single dash (-) in <code-end> denotes the maximum Unicode code point (0x10ffff).
    e.g. ./{filename} -code 0x0 0x7f
         ./{filename} -code 0 127
         ./{filename} -code - -
     
  -name <name-substring>
    Search for Unicode info matching <name-substring>.
    e.g. ./{filename} -name GREEK
         ./{filename} -name greek"""

    print(usage, file=sys.stderr)


class SearchMode(Enum):
    GENERAL = auto()
    CODE_RANGE = auto()
    NAME_SUBSTRING = auto()


def is_code(n: int) -> bool:
    return MIN_CODE <= n <= MAX_CODE


def is_char(s: str) -> bool:
    return isinstance(s, str) and len(s) == 1


def is_surrogate_code(n: int) -> bool:
    return MIN_SURROGATE_CODE <= n <= MAX_SURROGATE_CODE


def is_surrogate_char(s: str) -> bool:
    return is_char(s) and is_surrogate_code(ord(s))


def is_scalar_code(n: int) -> bool:
    return is_code(n) and not is_surrogate_code(n)


def is_scalar_char(s: str) -> bool:
    return is_char(s) and not is_surrogate_code(ord(s))


def main() -> None:
    args = sys.argv[1:]
    if not args:
        print_usage()
        sys.exit(1)

    for arg in args:
        print(arg)


if __name__ == "__main__":
    main()
