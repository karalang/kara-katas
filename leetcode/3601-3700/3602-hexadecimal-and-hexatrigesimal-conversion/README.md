# 3602. Hexadecimal and Hexatrigesimal Conversion

You are given an integer `n`. Return the
concatenation of the hexadecimal
representation of `n^2` and the
hexatrigesimal (base-36) representation
of `n^3`, both in uppercase digits
(`0-9`, then `A-Z`).

```
n = 13 -> "A91P1"
n = 36 -> "5101000"
```

In the first example `13^2 = 169`, which
is `A9` in hex, and `13^3 = 2197`, which
is `1P1` in base 36 (`1 * 36^2 + 25 * 36
+ 1`, with `P` the digit for 25), giving
`A91P1`. In the second, `36^2 = 1296` is
`510` in hex and `36^3` is exactly
`1000` in base 36, giving `5101000`.
Neither part ever has a leading zero;
the concatenation is unambiguous because
each part's length is fixed by the size
of the number it writes.

**Constraints:** `1 <= n <= 1000`. Each
arm is `fn concat_hex36(n: i64) ->
String` (the solution arm as
`Solution.concat_hex36`; the brute arm as
`concat_hex36_brute`). At the maximum,
`n^2 = 1000000` has 5 hex digits and
`n^3 = 1000000000` has 6 base-36 digits,
so answers run from 2 to 11 characters.
The arms also handle the out-of-constraint
`n <= 0` (answer `"00"`, zero written in
both bases).

## Approaches

The three arms convert by three genuinely
different mechanisms. The star arm peels
digits off the least significant end:
`x % base` is the next digit, looked up
in the table `0123456789ABC...XYZ` (whose
first 16 entries are the hex digits),
then `x / base` and repeat, reversing the
collected digits at the end. The Solution
arm never peels: the constraint bounds
the square below `16^5` and the cube
below `36^6`, so it walks fixed power
tables (`16^4` down to `16^0`, `36^5` down
to `36^0`) from the most significant
place, taking each digit as
`remainder / power`, skipping leading
zeros, and building digit characters
arithmetically. The brute arm uses no
division or modulo at all: it builds the
place values by repeated multiplication
and counts each digit out by literal
repeated subtraction -- subtract the place
value as many times as it fits, and the
count is the digit. The differential
checks all three against an independent
oracle that builds nothing: it parses a
candidate answer back at every split
point (left part in base 16, right part
in base 36, by Horner's rule) and asks
whether the parts are exactly `n^2` and
`n^3` with no leading zeros.

| file | mechanism |
|---|---|
| `concat_hex36.kara` ★ | iterative div/mod digit-table: peel `x % base` digits least-significant-first, look each up in `"0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"`, divide and repeat, then reverse; applied to `n^2` in base 16 and `n^3` in base 36 and concatenated; O(log n) time and space |
| `concat_hex36_solution.kara` | the Solution template's arm: positional powers descending -- fixed tables `16^4..16^0` and `36^5..36^0`, digit at each place is `remainder / power`, leading zeros skipped (units always emitted), digit characters built arithmetically (`'0' + d` / `'A' + d - 10`); O(1) time, eleven places at most |
| `concat_hex36_brute.kara` | the definition literally: place values built by repeated multiplication, each digit counted by repeated subtraction of the place value (up to 35 subtractions per base-36 digit, 15 per hex digit), no division or modulo in the conversion; O(log n) places |
| `differential.kara` | the three arms against an independent parse-back oracle (every split point Horner-parsed in bases 16/36, leading zeros rejected, parts must be exactly `n^2`/`n^3`), nineteen more properties |

Idiomatic probing notes. Everything probed
worked exactly as written; no diagnostics
and no gaps were found (classification:
none). In particular indexing a digit
table as `table.bytes()[x % base]`,
building the answer as a `Vec[u8]` and
converting with `String.from_utf8(out)
.unwrap()`, reversing by
`(0..digits.len()).rev()`, concatenating
with `String + String` and with
`push_str`, building a digit character
arithmetically as `(b'0' + d as u8) as
char` / `(b'A' + (d - 10) as u8) as char`
and `String.push(char)`, fixed
`Vec[i64]` power tables iterated with
`.iter()`, byte comparisons
`b >= b'0' and b <= b'Z'`, and
`ans.bytes()[i]` indexing all type-check
and run as spelled. No silent workaround
is hidden anywhere.

All three arms print the same 3 lines: the
two examples above plus `n = 1, 2, 3, 4,
5, 9, 10, 15, 16, 35, 37, 100, 255, 256,
999, 1000`, in order (`A91P1 5101000 11
48 9R 101S 193H 51K9 64RS E12LR 10035S
4C9X2Z 5591331 2710LFLS FE019VE9R
100009ZLDS F3A71GHL8FR F4240GJDGXS`); a
big case, every `n` in the whole
constraint range `1..=1000` folded in
order (`big case: checksum 66560570`);
and 1000 random cases from the LCG (seed
3602: `n = draw % 1000 + 1`, the full
constraint range) (`1000 random cases:
checksum 523423306`). The checksum folds
in each answer string as `check = (check
* 131 + length) % 1000000007`, then each
character's byte value as `check = (check
* 131 + byte) % 1000000007`, identically
in every arm, the differential and every
bench mirror. `concat_hex36.py` mirrors
the ★ arm (div/mod digit-table) and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle that
parses a candidate answer back: for every
split point, Horner-parse the left part in
base 16 and the right part in base 36,
reject leading zeros and out-of-base
digits, and check the parts are exactly
`n^2` and `n^3`. 1000 random cases from
the LCG (seed 3602, the same generation
as the harness).

| | property |
|---|---|
| P1 | every arm's answer parses back to `n^2`/`n^3` at some split |
| P2 | the arms agree |
| P3 | exactly one split parses back (unambiguous concatenation) |
| P4 | length equals the magnitude-threshold part lengths |
| P5 | neither part has a leading zero |
| P6 | every character is an uppercase alphanumeric digit |
| P7 | the hex part uses only digits below 16 |
| P8 | the last digit is `(n^3) % 36` |
| P9 | the hex part's last digit is `(n^2) % 16` |
| P10 | Horner-parsing the hex part gives `n^2` |
| P11 | Horner-parsing the base-36 part gives `n^3` |
| P12 | total length within `2..=11` |
| P13 | the examples and the maximum, one per arm (`13`, `36`, `1000`) |
| P14 | the minimum: `n = 1` gives `"11"` |
| P15 | out of constraint (`n <= 0`) every arm answers `"00"` |
| P16 | answer length is nondecreasing in `n` |
| P17 | scaling: `(4n)^2 = 16 * n^2`, so `4n`'s answer starts with `n`'s hex part plus `"0"` |
| P18 | a multiple of 6 cubes to a multiple of 36, so the answer ends in `'0'` |
| P19 | a multiple of 4 squares to a multiple of 16, so the hex part ends in `'0'` |
| P20 | digit-weighted reconstruction (places by repeated multiplication) of each part gives `n^2`/`n^3` |

All 28,000 checks pass: `1000 cases:
checksum 523423306, 28000 checks over 3
arms: 0 failures`. The checksum folds in
each star-arm answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 1000000
random `n` in `1..=1000` from the LCG
(seed 3602). Each case draws `n`,
converts its square and cube, and folds
the answer into the checksum. Every
implementation prints `1000000 random
cases: checksum 32521978`; that sink was
verified identical across the Kara
(`karac check` + `karac __mir-run`), Rust
(`rustc -O`, plus the overflow-checks-on
twin), C (`clang -O3`) and Python
mirrors, and `bench.sh` checks the
compiled Kara sink against the mirrors
before timing. Generation (the LCG draw)
is inside the timed region for every
implementation. The Go mirror is written
but untested -- no Go toolchain on this
machine.

BENCHTAB

Measured by hand under the build lock (load about 1.3-1.5, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 311 ms, Rust 218 ms (218 ms overflow-checks), C 98 ms, Python 4714 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
