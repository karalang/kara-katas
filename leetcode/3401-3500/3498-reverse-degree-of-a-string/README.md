# 3498. Reverse Degree of a String

Given a string `s`, calculate its **reverse
degree**. For each character, multiply its
position in the reversed alphabet (`'a'` = 26,
`'b'` = 25, ..., `'z'` = 1) with its position in
the string (1-indexed). Sum these products for
all characters in the string, and return the
reverse degree.

```
s = "abc"  ->  148
s = "zaza" ->  160
```

**Constraints:** `1 <= s.length <= 1000`; `s`
contains only lowercase English letters. Each
arm is `fn reverse_degree(s: ref String) -> i64`
(the solution arm as `Solution.reverse_degree`;
the brute arm as `reverse_degree_brute`),
keeping LeetCode's own method name
(`reverseDegree`) for the question. The arms
also handle the out-of-constraint empty string,
returning 0. The largest possible answer, 1000
copies of `'a'`, is `26 * (1 + ... + 1000) =
13013000`.

## Approaches

The answer is a weighted sum: each character
contributes its reversed-alphabet position times
its 1-based index. The three arms differ in how
they obtain the reversed position and fold the
terms.

| file | mechanism |
|---|---|
| `reverse_degree.kara` ★ | one iterator pipeline: `s.chars().enumerate().map(...)` with each term `(i + 1) * ('z' as i64 - c as i64 + 1)`, folded by `.sum()`; O(n) time, O(1) space |
| `reverse_degree_solution.kara` | the Solution template's arm: an explicit loop over `s.bytes()` with a 26-entry table of reversed positions (26 down to 1) indexed by the byte offset `b[i] - b'a'`, accumulating `(i + 1) * table[...]` by hand; no iterator pipeline, no code-point arithmetic; O(n) time, O(1) space besides the fixed table |
| `reverse_degree_brute.kara` | the statement literally: for each character, scan the reversed alphabet `"zyx...a"` until the character is found, so its 1-based place in the scan is its reversed position, and add `(i + 1) * (j + 1)`; no code-point arithmetic, no table; O(26 * n) time, O(1) space |
| `differential.kara` | the three arms against a right-to-left suffix oracle (scanning in reverse, the running suffix sum of reversed positions is added once per step, counting each character's position exactly as many times as its index), twelve more properties |

Idiomatic probing notes. The gap: there is no
direct char arithmetic -- the natural spelling
`'z' - c + 1` is rejected with
`error[E0208]: type 'char' does not implement
trait Sub` (at the `'z' - c` subexpression), so
the star arm spells the reversed position in
code points, `'z' as i64 - c as i64 + 1`, exactly
as written above; no silent workaround is hidden
anywhere else. Everything else probed worked as
written: `chars().enumerate().map(|(i, c)| ...)`
with a tuple-destructuring closure folded by
`.sum()` (and by `.fold(0, ...)`), byte
arithmetic `b'z' - b + 1` and table indexing by
`b[i] - b'a'` with no cast (an explicit
`as i64` there only earns a `lossless_cast`
warning), the nested `enumerate` alphabet scan
with `break` on the match, `s.chars().rev()` for
the oracle and the reversal property, the
mirrored string as a `chars().map(...)` collect
through `('a' as i64 + 'z' as i64 - c as i64) as
u8 as char`, `chars().take(n - 1).collect()` for
a prefix, `clone()` plus `push` / `push_str` for
the append and doubling properties, and
`Vec.filled(n, b'a')` into `String.from_utf8`
for the constant strings.

All three arms print the same 3 lines: the two
examples above plus `""`, `"a"`, `"z"`, `"aa"`,
`"zz"`, `"az"`, `"za"`, the full alphabet and
its reverse, `"aaa"`, `"mmm"`, `"q"`, `"yx"`,
`"ab"` and `"ba"` (order matters), `"zyx"`,
`"cba"` and `"hello"` (flattened: `148 160 0 26
1 78 3 28 53 3276 6201 156 84 10 8 76 77 14 152
228`); a big case, a string of length 1000 (the
constraint maximum) over the full alphabet from
the LCG (seed 1234567), which answers `big case:
checksum 6564730` (the answer itself is
`6564730`); and 1000 random cases from the LCG
(seed 3498: length in `1..=20` drawn first, then
letters over the full alphabet) (`1000 random
cases: checksum 243677601`). The checksums fold
in each answer as `check = (check * 131 + got) %
1000000007`. `reverse_degree.py` mirrors the ★
arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and a right-to-left suffix oracle: scanning
the string in reverse, the accumulator holds the
sum of the reversed-alphabet positions of the
suffix seen so far, and adding it to the total
once per step counts each character's position
exactly as many times as its 1-based index --
the definition regrouped, with no enumerate, no
table and no alphabet scan. 1000 random cases
from the LCG (seed 3498, the same generation as
the harness: length in `1..=20`, letters over
the full alphabet).

| | property |
|---|---|
| P1 | the three arms equal the suffix oracle |
| P2 | bounds: between `n(n+1)/2` (all `'z'`) and `26 * n(n+1)/2` (all `'a'`) |
| P3 | appending `'a'` adds exactly `26 * (n + 1)` |
| P4 | appending `'z'` adds exactly `n + 1` |
| P5 | dropping the last character removes between `n` and `26 * n` |
| P6 | `n` copies of `'a'` score `26 * n(n+1)/2` |
| P7 | `n` copies of `'z'` score `n(n+1)/2` |
| P8 | the first `n` letters of the reversed alphabet score the sum of squares `n(n+1)(2n+1)/6` |
| P9 | mirroring every letter (`a` <-> `z`) gives `27 * n(n+1)/2 - want` |
| P10 | the answer plus the reversed string's answer is `(n + 1)` times the sum of reversed positions |
| P11 | doubling the string gives `2 * want + n` times the sum of reversed positions |
| P12 | the first character alone scores its reversed position, in `1..=26`, no more than the full answer |
| P13 | the empty string scores 0 |
| P14 | the arms agree |

All 17,000 checks pass: `1000 cases: checksum
243677601, 17000 checks over 3 arms: 0
failures`. The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 5000 random strings
of length 1000 (the constraint maximum) over
the full alphabet from the LCG (seed 3498),
folding each answer into the checksum. Every
implementation prints `5000 random cases:
checksum 830757875`; that sink was verified
identical across the Kara, Rust (including
overflow-checks), C and Python mirrors, and
`bench.sh` checks the compiled Kara sink against
the mirrors before timing. Generation is inside
the timed region for every implementation; per
case it draws 1000 letters and then runs the
enumerate/map/sum pipeline over them, so
generation and the weighted sum are comparable
shares. The Go mirror is written but untested --
no Go toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (load about 2.5 falling, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 28 ms, Rust 22 ms (23 ms overflow-checks), C 20 ms, Python 2.92 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
