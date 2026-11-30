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
MIN_CODE_POINT = 0x0
MAX_CODE_POINT = 0x10ffff
MIN_SURROGATE = 0xd800
MAX_SURROGATE = 0xdfff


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
         ./{filename} -code - -
     
  -name <name-substring>
    Search for Unicode info matching <name-substring>.
    e.g. ./{filename} -name GREEK
         ./{filename} -name greek\
"""
    print(usage, file=sys.stderr)


class SearchMode(Enum):
    GENERAL = auto()
    CODE_RANGE = auto()
    NAME_SUBSTRING = auto()


def is_code_point(code: int) -> bool:
    return MIN_CODE_POINT <= code <= MAX_CODE_POINT


def is_surrogate(code: int) -> bool:
    return MIN_SURROGATE <= code <= MAX_SURROGATE


def is_scalar_value(code: int) -> bool:
    return (
        is_code_point(code)
        and not is_surrogate(code)
    )


def is_char(char: str) -> bool:
    return isinstance(char, str) and len(char) == 1


def is_scalar(char: str) -> bool:
    return (
        is_char(char)
        and not is_surrogate(ord(char))
    )


def main() -> None:
    args = sys.argv[1:]
    if not args:
        print_usage()
        sys.exit(1)

    for arg in args:
        print(arg)


if __name__ == "__main__":
    main()
