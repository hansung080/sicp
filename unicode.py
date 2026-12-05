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
  {filename} [<mode>] <arguments>...

Modes:
  [<chars>...] [<codes>...] [<names>...]
    Search for Unicode info exactly matching <chars>, <codes>, or <names>.
    <chars> must be Unicode characters.
    <codes> can be specified as binary (0b...), octal (0o...), decimal, or hexadecimal (0x...),
    ranging from {MIN_CODE:#x} to {MAX_CODE:#x}, including surrogates ({MIN_SURROGATE_CODE:#x}–{MAX_SURROGATE_CODE:#x}).
    <names> can be specified as uppercase or lowercase.
    e.g. {filename} Ͱ 0x370 'GREEK CAPITAL LETTER HETA'
         {filename} Ͱ 880 'greek capital letter heta'
    
  -code <start> <end>
    Search for Unicode info within the range from <start> to <end> (inclusive).
    A single dash (-) in <start> denotes the minimum Unicode code point ({MIN_CODE:#x}),
    and a single dash (-) in <end> denotes the maximum Unicode code point ({MAX_CODE:#x}).
    e.g. {filename} -code 0x0 0x7f
         {filename} -code 0 127
         {filename} -code - -
     
  -name <substring>
    Search for Unicode info matching <substring>.
    e.g. {filename} -name GREEK
         {filename} -name greek"""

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
        start: int  # inclusive
        end: int    # inclusive

    @dataclass(frozen=True)
    class NameSubstring:
        substring: str  # uppercase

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
                return cls(mode=Args.NameSubstring(substring=args[1].upper()))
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


SURROGATE_CHAR = "<surrogate>"
NO_NAME = "<no name>"


def to_char(code: int) -> str:
    if is_surrogate_code(code):
        return SURROGATE_CHAR
    else:
        return chr(code)


def to_code_str(code: int) -> str:
    return f"U+{code:04X} ({code})"


def to_name(code: int) -> str:
    try:
        return unicodedata.name(chr(code))
    except ValueError:
        return NO_NAME


CHAR_HEADER = "CHAR"
CODE_HEADER = "CODE"
NAME_HEADER = "NAME"

CHAR_WIDTH = max(len(CHAR_HEADER), len(SURROGATE_CHAR)) + 2
CODE_WIDTH = max(len(CODE_HEADER), len(to_code_str(MAX_CODE))) + 2


def print_header() -> None:
    print(f"{CHAR_HEADER:<{CHAR_WIDTH}}{CODE_HEADER:<{CODE_WIDTH}}{NAME_HEADER}")


def print_unicode(code: int) -> None:
    print(f"{to_char(code):<{CHAR_WIDTH}}{to_code_str(code):<{CODE_WIDTH}}{to_name(code)}")


def main() -> None:
    args = Args.from_argv_or_exit(sys.argv)
    print_header()

    match args.mode:
        case Args.ExactMatch(codes):
            for code in codes:
                print_unicode(code)
        case Args.CodeRange(start, end):
            for code in range(start, end + 1):
                print_unicode(code)
        case Args.NameSubstring(substring):
            for code in range(MIN_CODE, MAX_CODE + 1):
                try:
                    name = unicodedata.name(chr(code))
                except ValueError:
                    continue
                if substring in name:
                    print_unicode(code)
        case _:
            raise AssertionError(f"unexpected mode {args.mode!r}")


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:
        sys.stdout = None  # Prevent another error during interpreter shutdown.
