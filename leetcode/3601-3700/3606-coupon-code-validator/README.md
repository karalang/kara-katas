# 3606. Coupon Code Validator

You are given three arrays of
length `n`: `code`, `businessLine`
and `isActive`, describing `n`
coupons. A coupon is valid when
its code is non-empty and consists
only of alphanumeric characters
or `_`, its business line is one
of `electronics`, `grocery`,
`pharmacy`, `restaurant`, and it
is active. Return the valid codes
sorted first by business line in
the order electronics, grocery,
pharmacy, restaurant, then
lexicographically by code.

```
code = ["SAVE20", "", "PHARMA5",
        "SAVE@20"]
businessLine = ["restaurant",
  "grocery", "pharmacy", "restaurant"]
isActive = [true, true, true, true]
-> ["PHARMA5", "SAVE20"]

code = ["GROCERY15",
        "ELECTRONICS_50", "DISCOUNT10"]
businessLine = ["grocery",
  "electronics", "invalid"]
isActive = [false, true, true]
-> ["ELECTRONICS_50"]
```

In the first example the empty
code and `SAVE@20` (the `@`) are
invalid; of the two survivors the
pharmacy coupon sorts before the
restaurant one. In the second,
`GROCERY15` is inactive and
`DISCOUNT10` has an unknown
business line, leaving only
`ELECTRONICS_50`. Lexicographic
order is plain string order:
capitals before `_` before
lowercase, and `E10` before `E2`.

**Constraints:** `1 <= n <= 100`,
code and business-line lengths at
most `100`, printable ASCII. Each
arm is `fn validate_coupons(code:
ref Vec[String], business_line:
ref Vec[String], is_active: ref
Vec[bool]) -> Vec[String]` (the
solution arm as
`Solution.validate_coupons`; the
brute arm as
`validate_coupons_brute`). Only
the first `min(len)` entries of
the three arrays are considered,
so mismatched lengths degrade
gracefully, and the empty input
answers `[]` in every arm.

## Approaches

Validity is three independent
checks -- code shape, known
business line, active -- and the
ordering is a two-level key:
business-line rank (electronics
0, grocery 1, pharmacy 2,
restaurant 3), then the code
itself. The star arm makes that
key literal: filter the entries
down to `(rank, code)` pairs and
`sort_by_key` on the tuple, then
project the codes back out. The
Solution arm never compares
across categories: with only four
business lines, each valid code
drops into its category's bucket,
each bucket sorts on its own, and
the buckets concatenate in
category order. The brute arm
uses no sort at all: it repeatedly
scans every entry and emits the
smallest remaining valid coupon
under the hand-spelled (rank,
code) comparison, marking it used,
until none remain. The
differential checks all three
against an independent oracle
that inserts each valid coupon
into its place in a growing sorted
list.

| file | mechanism |
|---|---|
| `validate_coupons.kara` ★ | filter to `(rank, code)` pairs (rank = business-line position, validity via `chars().all(is_ascii_alphanumeric or '_')`), one `sort_by_key` on the tuple key `(rank, code)`, project codes out; `O(n log n)` time, `O(n)` space |
| `validate_coupons_solution.kara` | the Solution template's arm: four per-category buckets, each bucket sorted with plain string `sort()`, concatenated in category order -- no cross-category comparison ever; validity as explicit ASCII ranges; `O(n log n)` worst-case time, `O(n)` space |
| `validate_coupons_brute.kara` | the statement literally by repeated selection: scan all entries, emit the smallest remaining valid coupon under the hand-spelled (rank, code) comparison, mark used, repeat; validity by lookup in the allowed-alphabet string; `O(n^2)` scans, `O(n)` space |
| `differential.kara` | the three arms against an independent oracle (insertion into a growing sorted list: linear scan for the first strictly greater `(rank, code)` pair, then `insert`; rank by searching the category list -- no tuple-key sort, no buckets, no repeated selection), twenty-one properties in all, plus the structured harness cases, the 200 big-case arrays, degenerate inputs, a 200-coupon pattern, and 5000 coupons on the star and Solution arms |

Idiomatic probing notes. The
natural shapes mostly checked as
written: `code.chars().all(|c|
c.is_ascii_alphanumeric() or c ==
'_')`, string `<` and `sort()` in
plain ASCII lexicographic order,
`Vec[String].contains(...)`,
`Vec.insert(pos, pair)`, building
strings by collecting a
`Vec[char]`, and `String.push`
for the length-100 code. Two
diagnostics are worth recording.
First, the tuple sort key cannot
move the code out of the borrowed
pair: `pairs.sort_by_key(|p| (p.0,
p.1))` fails with `error[E0516]:
cannot move a non-Copy value out
of a borrowed place: take a copy
with .clone()`, so the star key
is `(p.0, p.1.clone())` (the same
clone the filter and the final
projection need). Second,
`allowed.contains(c)` for a
`char c` fails with
`error[E0200]: 'contains' takes a
Str pattern, found 'char'`, so
the brute arm spells alphabet
membership as
`allowed.chars().any(|a| a == c)`.
Both are the designed ownership
and API shapes with the fix named
in the diagnostic, not language
gaps (classification: none).

All three arms print the same 3
lines. The first line is the
answers of the two examples above
plus extras, each answer printed
as `[code,code,...]` (empty as
`[]`), in order: all four
categories shuffled, one category
in raw ASCII order (`0`, `A`, `Z`,
`_`, `a`, `b`), prefix codes (`A`,
`AB`, `ABC`, `A_`), a duplicate
code kept twice across
categories, everything inactive,
invalid codes (empty, space, `-`,
`.`, `@`) beside one good code,
invalid business lines (trailing
space, capitalised, truncated,
empty, unknown) beside one good
line, underscore/digit-only
codes, the empty input, a lone
valid and a lone inactive coupon,
category order beating
lexicographic order, case-
sensitive ordering of `SAVE20`
variants, numeric suffixes in
lexicographic order (`E1`, `E10`,
`E2`), a mixed active/inactive
shuffle, a lone invalid line, an
empty code beside a good one, and
a long code: `[PHARMA5,SAVE20]
[ELECTRONICS_50] [E1,G1,P1,R1]
[0,A,Z,_,a,b] [A,AB,ABC,A_] [X,X]
[] [OK1] [C6] [123,_9a,___] []
[ONLY] [] [m9,A9,z9]
[SAVE20,Save20,save20]
[E1,E10,E2] [E0,E1,G1,P1] [] [A]
[A,long_code_0123456789]`; a big
case folding the answers of 200
deterministic arrays (`t` in
`0..200`, `n = 1 + t % 12`, code
`i` of length `1 + (i + t) % 6`
over a 16-char alphabet including
`@`, `-` and space, business line
from the four valid lines plus
`invalid`, `Electronics` and the
empty string, active exactly when
`(i + t) % 3 != 0`) (`big case:
checksum 53705090`); and 1000
random cases from the LCG (seed
`3606`: `n` uniform in `1..10`,
code length uniform in `0..6` over
a 12-char alphabet including `@`,
`-` and space, business line
uniform over the same seven
options, active with probability
`3/4`) (`1000 random cases:
checksum 893215179`). Every
checksum folds a result list as
`check = fold(check, len)`, then
per code `fold(check, code
length)` and `fold(check, char
code)` per character, where
`fold(check, v) = (check * 131 +
v) % 1000000007`.
`validate_coupons.py` mirrors the
★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies
of the three arms and an
independent oracle. The oracle
shares no ordering mechanism with
any arm: it inserts each valid
coupon into a growing sorted list
(linear scan for the first
strictly greater `(rank, code)`
pair, then `insert`), with rank
found by searching the category
list. No tuple-key sort, no
per-category buckets, and no
repeated selection of the smallest
remaining. Cases are 1000 random
cases from the LCG (seed `3606`,
the same generation as the
harness), the 200 big-case arrays,
the structured harness cases, and
degenerate inputs: empty input,
mismatched array lengths,
length-100 codes (one valid, one
spoiled by a trailing `@`), a
200-coupon fixed pattern on all
arms, and 5000 coupons (half
inactive, 2500 valid) on the star
and Solution arms.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, `[PHARMA5,SAVE20]` and `[ELECTRONICS_50]`, on the star arm |
| P6 | the answer length is at most `n` and exactly the literal valid-coupon count |
| P7 | every returned code is itself a valid code (non-empty, alphanumeric or `_`) |
| P8 | returned codes are drawn from the input codes, with multiplicity |
| P9 | with nothing active the answer is empty |
| P10 | appending a coupon with a bad code changes nothing |
| P11 | appending a coupon with an unknown business line changes nothing |
| P12 | appending an inactive coupon changes nothing |
| P13 | reversing the input leaves the answer unchanged |
| P14 | rotating the input leaves the answer unchanged |
| P15 | activating everything keeps the answer as a subsequence of the new answer |
| P16 | dropping the last coupon leaves a subsequence of the answer |
| P17 | each generated case is in the valid domain: `n` in `1..10`, equal lengths, code lengths at most `6` over the 12-char alphabet, business lines among the seven options |
| P18 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum, `893215179`) |
| P19 | the structured harness cases and degenerate inputs, all arms against the oracle; length-100 codes answering `[B, A...A]`; the 200-coupon pattern on all arms; 5000 coupons answering 2500 codes starting with `C0`, star and Solution arms agreeing |
| P20 | the 200 big-case arrays, star arm against the oracle, folding to the harness big checksum `53705090` |
| P21 | empty answers, answers of at least four codes, and cases where something is filtered out all actually occur among the random cases |

All 17,299 checks pass: `1000
cases: checksum 893215179, 17299
checks over 3 arms: 0 failures`.
The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 16
cases generated in the loop. Each
case has `n = 20000` coupons drawn
from the LCG seeded `3606`
(`state = (state * 1103515245 +
12345) % 2147483648`, draw `state
/ 65536`), continuing across
cases. Per coupon: code length
`4 + draw % 9`, then that many
characters from the 64-char
alphabet `A-Za-z0-9_@` (so about
one code in eight contains `@` and
is invalid), business line from
the four valid lines plus
`invalid` and `Electronics`, and
active exactly when `draw % 4 !=
0`. Generation is inside the timed
region for every implementation.
The sink folds each result as in
the harness: result length, then
per code its length and char
codes, `fold(check, v) = (check *
131 + v) % 1000000007`. Every
implementation prints `16 cases:
checksum 211943721`; that sink was
verified on the Kara bench source
(`karac check` and `karac
__mir-run`), the Rust mirror
(`rustc -O`), the C mirror
(`clang -O3`) and the Python
mirror. The Kara bench binary is
built and measured by the
coordinator; the Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load about 1.5, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 285 ms, Rust 282 ms (287 ms overflow-checks), C 87 ms, Python 1980 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.

