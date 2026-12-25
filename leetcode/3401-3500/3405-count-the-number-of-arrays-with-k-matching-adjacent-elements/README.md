# 3405. Count the Number of Arrays with K Matching Adjacent Elements

Given integers `n`, `m` and `k`, count the arrays of
length `n` with every value in `1..m` that have exactly
`k` indices `i` (with `1 <= i < n`) where
`arr[i - 1] == arr[i]`. Return the count modulo
`10^9 + 7`.

```
n = 3, m = 2, k = 1  ->  4
n = 4, m = 2, k = 2  ->  6
n = 5, m = 2, k = 0  ->  2
```

**Constraints:** `1 <= n, m <= 10^5`; `0 <= k <= n - 1`.
Each arm is
`fn count_good_arrays(n: i64, m: i64, k: i64) -> i64`
(the solution arm as `Solution.count_good_arrays`; the
brute arm as `count_good_arrays_brute`).

The closed form behind the first two arms: choose which
`k` of the `n - 1` adjacent slots match
(`C(n - 1, k)` ways), choose the first value freely
(`m` ways), and each of the `n - k - 1` non-matching
slots must differ from its predecessor (`m - 1` ways
each), for `C(n - 1, k) * m * (m - 1) ^ (n - k - 1)`.

## Approaches

| file | mechanism |
|---|---|
| `count_the_number_of_arrays_with_k_matching_adjacent_elements.kara` ★ | the closed form with the binomial read off factorial and inverse-factorial tables precomputed up to `n` on every call; the inverse factorial is seeded by Fermat's little theorem (`fact[n] ^ (MOD - 2)`) and walked back down, O(n) time and space per call |
| `count_the_number_of_arrays_with_k_matching_adjacent_elements_solution.kara` | the Solution template's arm: the same closed form, but the binomial is built multiplicatively with no tables -- fold the `min(k, n - 1 - k)` numerator terms in one at a time, dividing by `i` at step `i` through its modular inverse, O(min(k, n - 1 - k) log MOD) time and O(1) space |
| `count_the_number_of_arrays_with_k_matching_adjacent_elements_brute.kara` | enumerate every array by recursion over positions, trying each value `1..m` at each slot and tallying the arrays whose adjacent-equal count lands exactly on `k`, with two prunes (matches already over `k`; matches plus the slots still to come under `k`); O(m ^ n) leaves in general, but a single branch per position when `m = 1` |
| `differential.kara` | the three arms against a DP-table oracle (positions × matches: repeat the previous value for one more match, or differ in `m - 1` ways), nine more properties |

Idiomatic probing notes. The one gap: there is no
modular exponentiation in the language -- neither a free
`pow_mod` (probed: `error[E0100]: undefined name
'pow_mod'`) nor an `i64` method (probed: `error[E0236]:
no method 'pow_mod' on type 'i64'`). Plain `pow` exists
but overflows long before a modular exponent finishes,
so every arm that needs one writes the square-and-
multiply by hand (ledger row
B-2026-12-24-11). Everything else is there:
`Vec.filled(n + 1, 1)` builds the tables,
`(1..n + 1).rev()` walks the inverse factorial back
down, and the brute arm's 100000-deep single-branch
recursion on the big case runs fine under the
interpreter. `karac fmt --check` would collapse the
harness's shown-case list onto one line, exactly as it
would for the neighbouring katas; the list stays in the
pattern's one-case-per-line shape.

All three arms print the same 3 lines: the examples
above plus `(1, 1, 0)`, `(1, 100000, 0)`, `(2, 1, 1)`,
`(2, 1, 0)`, `(2, 5, 0)`, `(2, 5, 1)`, `(3, 1, 2)`,
`(3, 1, 1)`, `(3, 3, 0)`, `(3, 3, 1)`, `(3, 3, 2)`,
`(4, 3, 1)`, `(5, 3, 2)` and `(6, 3, 2)`
(`4 6 2 1 100000 1 0 20 5 1 0 12 12 3 36 72 240`); a
big case at the constraint maximum, `n = 100000` with
`m = 1` and `k = 99999`, where the only array is all
ones (`big case: 1`) -- chosen so all three arms can run
it: the star rebuilds its 100001-entry tables, the
solution arm's multiplicative binomial folds zero terms
(`min(k, n - 1 - k) = 0`), and the brute enumeration is
one branch per position; and 2000 random cases from the
LCG (`n` in 1..8, `m` in 1..3, `k` in 0..n - 1, small
enough for the brute arm to enumerate)
(`2000 random cases: checksum 773823757`). The checksum
folds each answer in as
`check = (check * 131 + got) % 1000000007`.
`count_the_number_of_arrays_with_k_matching_adjacent_elements.py`
mirrors the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
DP-table oracle: after the first element there are `m`
arrays with 0 matches, and appending an element either
repeats the previous value (1 choice, one more match) or
differs (`m - 1` choices, matches unchanged) -- no arm
builds this table. 1500 random cases from the LCG
(`n` in 1..7, `m` in 1..3, `k` in 0..n - 1).

| | property |
|---|---|
| P1 | the three arms equal the DP-table oracle |
| P2 | the counts over all `k` partition the `m ^ n` arrays |
| P3 | `k = n - 1` forces a constant array: exactly `m` |
| P4 | `k = 0` is `m * (m - 1) ^ (n - 1)` literally |
| P5 | binomial symmetry, cross-multiplied: `a(k)` and `a(n - 1 - k)` differ only in the power of `m - 1` |
| P6 | appending an element: `a(n + 1, m, k) = a(n, m, k) * (m - 1) + a(n, m, k - 1)` |
| P7 | `m = 1` leaves the single all-ones array, matching everywhere and nowhere else |
| P8 | the count is a residue, positive exactly when an array exists at these sizes |
| P9 | consecutive-`k` ratio, cross-multiplied: `a(k + 1) * (k + 1) * (m - 1) = a(k) * (n - 1 - k)` |
| P10 | the arms agree |

All 21,000 checks pass: `1500 cases: checksum 147955822,
21000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 queries from the LCG,
each at `n = 100000` with `m` in 1..100000 and `k` in
0..99999, so every call rebuilds both 100001-entry
factorial tables, folding each answer into the checksum.
Every implementation prints
`200 queries: checksum 47705676`; that sink was verified
identical across the Kara, Rust, C and Python mirrors.
Generation is inside the timed region for every
implementation.

BENCHTAB

Measured by hand under the build lock (load average
about 1.8 at the start and 1.7 at the end, with
sibling katas benching on the same VM, so the medians are
soft), one warmup run then medians of 5 runs: Kara
337 ms, Rust 614 ms (617 ms with overflow
checks on), C 580 ms, and Python 8.2 s (median of 3).
The Go mirror is written but untested -- no Go toolchain
on this machine.
