"""Decode one run-length encoded input file."""
from os import environ, listdir

LETTERS = (b"a", b"b", b"c", b"d", b"e", b"f", b"g", b"h", b"i",
           b"j", b"k", b"l", b"m", b"n", b"o", b"p", b"q", b"r",
           b"s", b"t", b"u", b"v", b"w", b"x", b"y", b"z")
TO_INDEX = bytes.maketrans(
    b"abcdefghijklmnopqrstuvwxyz",
    bytes(range(26)),
)
TO_SPACE = bytes.maketrans(
    b"abcdefghijklmnopqrstuvwxyz",
    b" " * 26,
)
DELETE_COUNTS = b"0123456789\n"

input_dir = environ.get("MAKEFUN_INPUT_DIR", "/input")
output_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = listdir(input_dir)[0]

with open(input_dir + "/" + name, "rb") as source:
    data = source.read()

# Letter indices: map a-z to 0-25 and delete the count digits.
indices = data.translate(TO_INDEX, DELETE_COUNTS)
# Count tokens: letters become spaces, so split yields the counts.
counts = data.translate(TO_SPACE).split()
# Repeat each letter its count times in C-backed map loops, then join once.
result = b"".join(map(
    bytes.__mul__,
    map(LETTERS.__getitem__, indices),
    map(int, counts),
))

output_name = name[:-3] + ".out"
with open(output_dir + "/" + output_name, "wb") as destination:
    destination.write(result)
    destination.write(b"\n")
