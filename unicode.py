#!/usr/bin/env python3
from __future__ import annotations

import sys
import unicodedata
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Self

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

S_RESET = "\x1b[0m"
S_RED_BOLD = "\x1b[1;31m"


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
    ranging from {MIN_CODE:#x} to {MAX_CODE:#x}, including surrogates ({MIN_SURROGATE_CODE:#x}–{MAX_SURROGATE_CODE:#x}).
    <names> can be specified as uppercase or lowercase.
    e.g. ./{filename} Ͱ 0x370 'GREEK CAPITAL LETTER HETA'
         ./{filename} Ͱ 880 'greek capital letter heta'
    
  -code <start> <end>
    Search for Unicode info within the range from <start> to <end>.
    A single dash (-) in <start> denotes the minimum Unicode code point ({MIN_CODE:#x}),
    and a single dash (-) in <end> denotes the maximum Unicode code point ({MAX_CODE:#x}).
    e.g. ./{filename} -code 0x0 0x7f
         ./{filename} -code 0 127
         ./{filename} -code - -
     
  -name <substring>
    Search for Unicode info matching <substring>.
    e.g. ./{filename} -name GREEK
         ./{filename} -name greek"""

    print(usage, file=sys.stderr)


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


def to_int(s: str) -> int | None:
    try:
        return int(s, 0)
    except ValueError:
        return None


class ArgumentError(ValueError):
    pass


@dataclass(frozen=True)
class Args:
    @dataclass(frozen=True)
    class ExactMatch:
        codes: list[int]

    @dataclass(frozen=True)
    class CodeRange:
        start: int
        end: int

    @dataclass(frozen=True)
    class NameSubstring:
        substring: str

    # Without the `Args.` prefix, Mypy reports no errors, but IntelliJ IDEA reports an error.
    type Mode = Args.ExactMatch | Args.CodeRange | Args.NameSubstring

    mode: Mode

    @classmethod
    def from_argv(cls, argv: Sequence[str]) -> Self:
        args = argv[1:]
        if not args:
            raise ArgumentError("no arguments")

        match args[0]:
            case "-code":
                if len(args) != 3:
                    raise ArgumentError("invalid number of arguments for -code <start> <end>")

                if args[1] == "-":
                    start = MIN_CODE
                elif (start := to_int(args[1])) is not None:
                    if start < MIN_CODE:
                        start = MIN_CODE
                else:
                    raise ArgumentError(f"invalid integer {args[1]!r}")

                if args[2] == "-":
                    end = MAX_CODE
                elif (end := to_int(args[2])) is not None:
                    if end > MAX_CODE:
                        end = MAX_CODE
                else:
                    raise ArgumentError(f"invalid integer {args[2]!r}")

                return cls(mode=Args.CodeRange(start=start, end=end))
            case "-name":
                if len(args) != 2:
                    raise ArgumentError("invalid number of arguments for -name <substring>")
                return cls(mode=Args.NameSubstring(substring=args[1]))
            case _:
                codes = []
                for arg in args:
                    if is_char(arg):
                        codes.append(ord(arg))
                    elif (code := to_int(arg)) is not None:
                        if not is_code(code):
                            raise ArgumentError(f"code {arg} out of range {MIN_CODE:#x}–{MAX_CODE:#x} ({MIN_CODE}–{MAX_CODE})")
                        codes.append(code)
                    else:
                        try:
                            codes.append(ord(unicodedata.lookup(arg)))
                        except KeyError:
                            raise ArgumentError(f"unknown name {arg!r}")
                return cls(mode=Args.ExactMatch(codes=codes))

    @classmethod
    def from_argv_or_exit(cls, argv: Sequence[str]) -> Self:
        try:
            return cls.from_argv(argv)
        except ArgumentError as e:
            if str(e) == "no arguments":
                print_usage()
            else:
                print(f"{S_RED_BOLD}error{S_RESET}: {e}", file=sys.stderr)
            sys.exit(1)


def main() -> None:
    args = Args.from_argv_or_exit(sys.argv)
    print(args)


if __name__ == "__main__":
    main()
