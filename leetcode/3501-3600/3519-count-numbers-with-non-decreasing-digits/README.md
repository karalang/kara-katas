# 3519. Count Numbers with Non-Decreasing Digits

You are given two decimal strings `l`
and `r` and an integer `b`. Count the
integers `x` with `l <= x <= r` whose
representation in base `b` has
non-decreasing digits, and return the
count modulo `10^9 + 7`. The number zero
counts: its representation is `"0"`.

```
l = "23", r = "28", b = 8   -> 3
l = "2", r = "7", b = 2     -> 2
```

In the first example the qualifying
numbers are 23, 27 and 28, which are
`27`, `33` and `34` in base 8. In the
second they are 3 and 7, which are `11`
and `111` in base 2.

**Constraints:** `1 <= l.length <=
r.length <= 100`; `l` and `r` consist of
decimal digits with no leading zeros
(except the number zero itself);
`l <= r`; `2 <= b <= 10`. Each arm is
`fn count_numbers(l: ref String,
r: ref String, b: i64) -> i64` (the
solution arm as
`Solution.count_numbers`; the brute arm
as `count_numbers_brute`), keeping
LeetCode's own method name
(`countNumbers`) for the question. The
arms also handle the out-of-constraint
cases of a base outside `2..10`, an empty
bound, and `l > r` (answer `0`).

## Approaches

The bounds have up to 100 decimal
digits, so no machine integer holds
them; every fast arm first converts a
bound to base `b` by repeated division
of its decimal digit vector (at most 333
digits in base 2), then counts
`F(bound)`, the qualifying integers in
`[0, bound]`, and answers
`F(r) - F(l - 1)` modulo `10^9 + 7`,
with `l - 1` taken on the decimal
string. The two fast arms count `F`
differently; the brute arm does no
counting at all.

| file | mechanism |
|---|---|
| `count_numbers.kara` ★ | digit DP over the bound's base-`b` digits with tight / previous-digit / started state: the tight path is a single state, branches off it land in a loose table indexed by previous digit (transitions by prefix sum, O(b) per digit) plus one not-started count for the leading-zeros prefix, which is zero itself at the end |
| `count_numbers_solution.kara` | the Solution template's arm: stars and bars -- shorter lengths in closed form, `C(len + b - 2, b - 2)` non-decreasing sequences of each length over digits `1..b-1`, plus zero; the bound's own length by a tight walk where each smaller feasible digit `d` leaves `C(rem + choices - 1, choices - 1)` completions with `choices = b - d`; binomials from a Pascal table modulo `10^9 + 7` |
| `count_numbers_brute.kara` | the statement literally: enumerate every integer from `l` to `r` by incrementing the decimal digit vector, convert each to base `b` by repeated division, and check its digits directly; linear in the width of the range |
| `differential.kara` | the three arms against an independent oracle (recursive generation of every non-decreasing base-`b` digit sequence up to the length of `r`, counting the values in range), fifteen more properties |

Idiomatic probing notes. There is no
combinatorial helper to reach for: a
probe calling `comb(10, 3)` fails with
`error[E0100]: undefined name 'comb'`,
so the solution arm builds its own
Pascal table. Parsing a bound into a
machine integer is not an option at 100
digits, and the natural spelling is not
there either: `"12345".parse_i64()` fails
with `error[E0236]: no method
'parse_i64' on type 'String'`, the
diagnostic pointing at `i64.parse(s)` --
not used, since the string division is
the algorithm itself rather than a
workaround, and no silent workaround is
hidden anywhere else. Everything else
probed worked exactly as written:
`Vec.filled(b, 0)` for the DP table, a
`(Vec[i64], i64)` tuple return from the
division step, string `<` to order the
bench bounds and `l != "0"` for the
zero check, `Vec[(String, String, i64)]`
harness cases read as `c.0` / `c.1` /
`c.2`, an empty `for d in low..cur`
range when `low > cur` on a decreasing
bound digit, `clone()` on a digit
vector, and the oracle's recursion over
digit sequences.

All three arms print the same 3 lines:
the two examples above plus `("0", "0",
2)`, `("0", "9", 10)`, `("10", "19",
10)`, `("20", "29", 10)`, `("1", "100",
10)`, `("0", "100", 2)`, `("8", "8",
8)`, `("9", "9", 8)`, `("100", "200",
3)`, `("0", "1000", 10)`, `("5", "5",
2)` and `("28", "23", 8)` (the last out
of constraint: `l > r`, answer `0`), in
order: `3 2 1 10 9 8 54 7 0 1 5 220 0
0`; a big case, the range `[T - 100,
T + 99]` in base 3 where `T` is the
integer whose base-3 digits are 105 ones
then 105 twos -- non-decreasing by
construction and 100 decimal digits --
so `T` itself is the one qualifying
number in the range (`big case: checksum
1`) -- long bounds, but only 200 integers
wide, so the brute arm's literal
enumeration stays feasible on the
identical generation; and 1000 random
cases from the LCG (seed 3519: `lo` in
`0..10000` drawn first, then a width in
`0..=100`, then a base in `2..=10`)
(`1000 random cases: checksum
845825966`). The narrow width keeps the
brute arm feasible on the identical
generation. The checksums fold in each
answer as `check = (check * 131 + got)
% 1000000007`. `count_numbers.py`
mirrors the ★ arm (string division plus
digit DP) and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle:
recursive generation of every
non-decreasing base-`b` digit sequence
up to the length of `r` -- choose the
next digit at least the previous one,
prune when even the smallest completion
passes `r` -- counting the values that
land in `[lo, hi]`, plus zero itself.
No DP over a bound (the star arm), no
stars and bars (the solution arm), and
no enumeration of the range (the brute
arm). 1000 random cases from the LCG
(seed 3519, the same generation as the
harness: `lo` in `0..10000`, a width in
`0..=100`, a base in `2..=10`).

| | property |
|---|---|
| P1 | the three arms equal the sequence-generating oracle |
| P2 | the arms agree |
| P3 | splitting the range at its midpoint adds back up |
| P4 | the singleton `[lo, lo]` counts 1 exactly when `lo` itself has non-decreasing digits |
| P5 | the same for `[hi, hi]` |
| P6 | widening the range on the right never lowers the count, and adds at most the 18 new integers |
| P7 | shrinking the range from the left never raises the count |
| P8 | the single digits `0..b-1` are all non-decreasing: the count is `b` |
| P9 | everything below `b^3` is zero plus the stars-and-bars counts for lengths 1, 2 and 3 |
| P10 | `b^3` itself is `1000` in base `b`, decreasing, so it adds nothing |
| P11 | the count is between 0 and the width of the range |
| P12 | the complement: non-decreasing plus decreasing-somewhere is the whole range |
| P13 | the block `[b^2, b^2 + b - 1]` is `10d` in base `b`, always decreasing: count 0 |
| P14 | the block `[(b-1)b, (b-1)b + b - 1]` has exactly one non-decreasing number, the last one |
| P15 | the `F(r) - F(l - 1)` split against counting from zero |
| P16 | base 10 below 100: zero, nine single digits, and `C(10, 2) = 45` two-digit numbers, total 55 |

All 19,000 checks pass: `1000 cases:
checksum 845825966, 19000 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 400 queries.
Each query draws two 100-digit decimal
bounds from the LCG (seed 3519; first
digit in `1..9`, then 99 digits in
`0..9`), orders them, then draws a base
in `2..=10`, folding each answer into
the checksum as `check = (check * 131 +
ans) % 1000000007`. Every implementation
prints `400 queries: checksum
959541454`; that sink was verified
identical across the Kara, Rust
(including the overflow-checks twin), C
and Python mirrors, and `bench.sh`
checks the compiled Kara sink against
the mirrors before timing. Generation is
inside the timed region for every
implementation; it draws 201 numbers per
query against two 100-digit conversions
and digit DPs, so the queries dominate.
The Go mirror is written but untested --
no Go toolchain run for it.

BENCHTAB

Measured by hand under the build lock (load about 2.2, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 53 ms, Rust 77 ms (73 ms overflow-checks), C 46 ms, Python 764 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
