# 3577. Count the Number of Computer Unlocking Permutations

There are `n` computers labelled `0` to
`n - 1`, each with a password of complexity
`complexity[i]`. The password of computer
`0` is already decrypted, so computer `0`
starts unlocked. Any other computer `i` can
be unlocked once some already-unlocked
computer `j` with `j < i` and
`complexity[j] < complexity[i]` is available
to decrypt its password. Count the
permutations of `[0, ..., n - 1]` that are
valid unlocking orders, modulo
`1000000007`.

```
complexity = [1,2,3] -> 2
complexity = [3,3,3,4,4,4] -> 0
```

In the first example the valid orders are
`[0,1,2]` and `[0,2,1]`: computer `0`
starts unlocked and heads the order, and
its complexity `1` is below both `2` and
`3`, so it can unlock either remaining
computer directly and the tail may appear
in any order. In the second example,
computers `1` and `2` tie computer `0` at
complexity `3`, so neither can ever be
unlocked -- the only earlier computer that
could help is `0`, whose complexity is not
strictly smaller -- and the count is `0`.

**Constraints:** `2 <= n <= 10^5` and
`1 <= complexity[i] <= 10^9`. Each arm is
`fn count_permutations(complexity: ref
Vec[i64]) -> i64` (the solution arm as
`Solution.count_permutations`; the brute
arm as `count_permutations_brute`). The
factorial accumulation stays in `i64`
easily: the running answer is below
`1000000007` and each factor is at most
`10^5`, so each product is below `10^14`.

## Approaches

One observation drives two of the three
arms. Computer `0` starts unlocked, so it
heads every valid order, and since `0 < i`
for every other computer, computer `0`
alone can unlock `i` exactly when
`complexity[0] < complexity[i]`. If that
holds for every `i > 0` -- `complexity[0]`
is the unique minimum -- the tail may be
ordered arbitrarily, giving `(n - 1)!`
orders. If instead some `i > 0` has
`complexity[i] <= complexity[0]`, the
smallest such `i` can never be unlocked:
computer `0` is not strictly simpler, and
every other predecessor `j < i` has
`complexity[j] > complexity[0] >=
complexity[i]`, so no predecessor is
strictly simpler either. The answer is
then `0`. The star arm tests this with a
direct scan and an iterative factorial;
the Solution arm tests it by sorting a
copy and checking the unique minimum, with
a recursive range-product factorial; the
brute arm ignores the observation entirely
and enumerates permutations literally, so
the differential can check all three
against an independent subset-DP oracle.

| file | mechanism |
|---|---|
| `count_permutations.kara` ★ | scan the tail once: any `complexity[i] <= complexity[0]` answers `0`; otherwise accumulate `(n - 1)!` in an iterative loop modulo `1000000007`; `O(n)` |
| `count_permutations_solution.kara` | the Solution template's arm: clone and sort the input, answer `0` unless the sorted copy starts with `complexity[0]` and its second element is strictly larger (unique minimum at index `0`), then compute `(n - 1)!` as a recursive range product splitting `[2, n - 1]` in half, so recursion depth is logarithmic; `O(n log n)` |
| `count_permutations_brute.kara` | the statement literally: every permutation is enumerated recursively by choosing the next unused computer, and each complete order is simulated -- it must start with computer `0`, and every later computer `i` needs an earlier `j < i` with `complexity[j] < complexity[i]`; no unique-minimum or factorial reasoning; `O(n! * n^2)`, small inputs only |
| `differential.kara` | the three arms against an independent oracle (DP over subsets of unlocked computers: `dp[mask]` counts valid orders of exactly the set `mask`, starting from `dp[{0}] = 1`, adding any `i` outside `mask` that has a strictly simpler predecessor inside it; no factorial or permutation enumeration), seventeen more properties, and an exhaustive sweep of every length-5 array over `[1,2,3,4]` plus the structured harness cases |

Idiomatic probing notes. There is no
standard-library factorial to call: probed
directly, a bare `factorial(5)` fails with
`error[E0100]: undefined name 'factorial'`,
so every arm accumulates the product by
hand (iteratively in the star arm, as a
recursive range product in the Solution
arm). A range product does exist --
`(1..5).product()` answers `24` and
`(2..6).fold(1, |a, b| a * b % 1000000007)`
answers `120` -- but the explicit loops
keep the modulo step and the bench mirrors
in lockstep. There is no collection
minimum either: `v.min()` fails with
`error[E0236]: no method 'min' on a
collection: 'min' is an iterator method, so
write '.iter().min()'`, and the suggested
`v.iter().min()` returns an `Option`
(printed `Some(1)`), needing `.unwrap()`.
Probed and working as written: sorting a
clone with `sorted.sort()` (sorting the
`ref` parameter in place is rejected with
`error[E0517]`, since `sort` writes its
receiver; `v.sorted()` also works and
returns a sorted copy, leaving the
original untouched); `v.iter().skip(1).all(
|x| *x > 1)` and the slice `v[1..]`, either
of which could spell the star scan;
bitmask subset tests `(mask >> i) & 1 ==
1` and `mask | (1 << i)` in the brute arm
and the oracle; recursion carrying `order:
mut ref Vec[i64]` and `count: mut ref
i64`, called with `mut order, mut count`,
with `order.pop()` bound to `_popped` to
undo a choice; and the
`Solution.count_permutations(complexity)`
call on the empty `struct Solution {{}}`.
No silent workarounds were needed.

All three arms print the same 3 lines. The
first line is the answers of the two
examples above (`2` and `0`) plus extras,
in order: `[1,2]` (the single remaining
computer); `[2,1]` (the only other computer
is simpler than computer `0`, so it can
never be unlocked); `[1,1]` (a tie with
computer `0` also blocks); `[2,3,4,5]`
(`3!` orders); `[1,3,2]` (the tail need not
be sorted, only above `complexity[0]`);
`[5,6,7,8,9,10]` (`5!` orders);
`[1,1000000000,999999999]` at the
constraint ceiling;
`[999999999,1000000000,1000000000]`
(duplicates in the tail are fine);
`[4,5,6,4]` (a late tie with
`complexity[0]` blocks everything);
`[4,5,3,6]` (a late smaller value blocks);
`[1,2,3,4,5,6,7,8]` (`7!` orders); and
`[2,3,3,3]` (a flat tail above
`complexity[0]`): `2 0 1 0 0 6 2 120 2 2 0
0 5040 6`; a big case folding the answer
for every length-5 array over the values
`[1,2,3,4]` (1024 arrays), where ties and
smaller tail values are common (`big case:
checksum 740037257`); and 1000 random cases
from the LCG (seed `3577`: `n` uniform in
`2..8`, values uniform in `1..4`, small
enough for the brute arm's permutation
enumeration and with many zero answers)
(`1000 random cases: checksum 927448675`).
Every checksum folds each answer as `check
= (check * 131 + got % 1000000007) %
1000000007`. `count_permutations.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with any arm:
it is a DP over subsets of unlocked
computers, where `dp[mask]` counts the
valid unlocking orders of exactly the set
`mask` (starting from `dp[{0}] = 1`), and
a computer `i` outside `mask` may be added
next when some `j` in `mask` has `j < i`
and `complexity[j] < complexity[i]`. The
answer is `dp` over the full set. No
unique-minimum test, no factorial, no
permutation enumeration. Cases are 1000
random cases from the LCG (seed `3577`, the
same generation as the harness), plus an
exhaustive sweep of every length-5 array
over `[1,2,3,4]`, the structured harness
cases, strictly increasing / all-equal /
strictly decreasing arrays, and two larger
factorials on the star arm, each checked
on all three arms where applicable.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, `2` and `0`, on the star arm |
| P6 | the answer is `0` or `(n - 1)!` modulo `1000000007` |
| P7 | the answer is `0` exactly when some later complexity is at most `complexity[0]` |
| P8 | reversing the tail preserves the answer |
| P9 | shifting every value by `7` preserves the answer |
| P10 | scaling every value by `3` preserves the answer |
| P11 | raising only the tail by `10` (past every possible `complexity[0]` in the random domain) unblocks everything: the answer becomes `(n - 1)!` |
| P12 | forcing a unique minimum at index `0` (head `1`, tail raised by `1`) gives `(n - 1)!` |
| P13 | appending a computer above `complexity[0]` multiplies a nonzero answer by `n` and keeps `0` at `0` |
| P14 | appending a computer tied with `complexity[0]` blocks everything: the answer is `0` |
| P15 | no arm mutates the caller's `complexity` |
| P16 | each generated case is in the valid domain: `n` in `2..8`, values in `1..4` |
| P17 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P18 | every length-5 array over `[1,2,3,4]`, plus the structured cases, all arms against the oracle |
| P19 | strictly increasing arrays of length `2..8` answer `(n - 1)!`; all-equal and strictly decreasing arrays answer `0` |
| P20 | larger factorials on the star arm: strictly increasing inputs of length `20` and `25` answer `19!` and `24!` modulo `1000000007` (`557316307` and `657629300`) |

All 18,140 checks pass: `1000 cases:
checksum 927448675, 18140 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 50 cases of
`n = 100000` generated in the loop from the
LCG (seed `3577`, continuing across cases):
`complexity[0] = 1` and each tail value is
`2 + draw % 1000000`, so every case is
unblocked and both the tail scan and the
`(n - 1)!` factorial loop run in full --
the factorial loop dominates the arm's own
work. Generation is inside the timed
region for every implementation. The sink
folds every answer as `check = (check *
131 + got % 1000000007) % 1000000007`.
Every implementation prints `50 cases:
checksum 415269995`; that sink was verified
on the Kara bench source (via `karac
__mir-run`), the Rust mirror (`rustc -O`,
and again with overflow checks on), the C
mirror (`clang -O3`) and the Python
mirror. The Go mirror is untested, no Go
toolchain.

BENCHTAB

Measured by hand under the build lock (load
about 2.7-3.3, sibling work on the same VM,
so medians are soft), one warmup then
medians of 5 whole-process runs (Python 3):
Kara 54 ms, Rust 62 ms (64 ms overflow-
checks), C 54 ms, Python 2608 ms. Sinks
identical across Kara/Rust/C/Python; Go
mirror untested, no Go toolchain.
