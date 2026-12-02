# 2604. Minimum Time to Eat All Grains

There are `n` hens and `m` grains on a line. You are given the initial
positions of the hens and the grains in two integer arrays `hens` and
`grains` of size `n` and `m` respectively. Any hen can eat a grain if
they are on the same position; the time taken for this is negligible,
and one hen can eat multiple grains. In 1 second, a hen can move right
or left by 1 unit, and the hens can move simultaneously and
independently of each other. Return the minimum time to eat all grains
if the hens act optimally.

```
hens = [3,6,7], grains = [2,4,7,9]                 ->  2
hens = [4,6,109,111,213,215], grains = [5,110,214] ->  1
```

**Constraints:** `1 <= hens.length, grains.length <= 2 * 10^4`;
`0 <= hens[i], grains[j] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `grains.kara` ★ | if every grain can be eaten in t seconds it can in more, so binary search the least t. To test a t, with hens and grains sorted, each hen in turn takes the leftmost grains not yet eaten: when the first of them lies left of it at distance d (at most t), the hen reaches right as far as the better of going left first (h + t - 2d) and going right first ((t - d) / 2 past h); otherwise it walks right for t. O((n + m) log) |
| `grains_blocks.kara` | the same binary search, tested grain by grain: each hen eats a run of neighbouring grains, in r - h from left of the run, h - l from right of it, and r - l plus the nearer end from inside it, and each run grows while that stays within t before the next hen takes over |
| `grains_naive.kara` | no search: with both sorted, the hens split the grains into runs in order, so a table over the first i hens and first j grains holds the least time, trying every run, empty or not, for hen i. O(n m^2) |
| `grains_rec.kara` | the binary search as recursion, the least t in [lo, hi] found in the lower half when the middle t is enough and in the upper half otherwise; the ★ arm's test. log deep |
| `grains_iter.kara` | iterators in the test: a `try_fold` over the hens carries how many grains are eaten, each hen adding the grains within its reach by `take_while` and `count`, and stopping at the first hen that cannot reach the next grain at all |
| `grains_solution.kara` | LeetCode's Rust template: `mut` `Vec<i32>` parameters sorted in place, `i64` arithmetic in a closure that tests a t, `usize` indices, and the answer cast back to `i32`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more (one hen on its grain, one hen between two grains, which goes to
the nearer first, two hens far from the one grain between them, and
one hen at 0 with grains at 0 and 10^9), then 1000 random cases of 1 to
6 hens and 1 to 6 grains at 0 to 30, and 3 of 150 hens and 150 grains
at 0 to 10^9, each as a total of the answers and a checksum.
`grains.py` mirrors the ★ arm and its output is byte-identical. The
mirror was checked against a table over runs of sorted grains for each
sorted hen, on the same 1003 random cases and the six fixed ones, and
the two agreed on all of them.

## Check and fix

`check` flagged none of the five Kāra arms as first written, and `karac
fix` finds nothing on them.

The template wrote `mut` before its two parameters, `Vec<i32>`,
`sort_unstable`, a closure with `-> bool`, `0usize`, `0i64` and
`3_000_000_000i64`, `for &h in`, `std::cmp::max`, `&&`, `(grains[j] as
i64)`, `let (mut lo, mut hi) = ...`, `struct Solution;` and a
`Solution::` call. `check` reports 14 errors and `karac fix` carries the
arm in one call, reporting 25 edits. The parameters become `hens: own
Vec[i32]` and `grains: own Vec[i32]`, each rebound with `let mut` before
it is sorted; `sort_unstable` becomes `sort`; the closure loses its
return type, the `&` its pattern, and `std::cmp::max` its path; `&&`
becomes `and`; the literal suffixes and the `as i64` widenings go, since
Kāra widens `i32` on its own; the tuple pattern becomes `let mut (lo,
hi) = ...`, with `mut` before the whole pattern; the struct gets its
braces and the `::` path becomes `.`. The `lo as i32` narrowing stands.
A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every way to share the grains out among the hens is tried,
each hen walking to the nearer end of its share and then to the far
end, and the answer is the least, over every sharing, of the slowest
hen's time. It checks 400 random cases of 1 to 4 hens and 1 to 5 grains
at 0 to 20, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the hens and the grains in reverse order: the same answer |
| P3 | a grain put at every hen's place: the same answer |
| P4 | every hen and grain mirrored (x to 20 - x): the same answer |
| P5 | every hen and grain at twice its place: twice the answer |
| P6 | each arm agrees with at least three of the other five |

P3 was first "every hen and grain 7 further right: the same answer",
which killed none of the thirty-one edits below, since every arm and
every edit compares places only with one another. It was replaced by the
property above: a hen passes its own place on any walk, so a grain
there changes nothing.

The differential prints `400 cases, total 2984: checksum 131259417,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against the
Python mirror. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a hen exactly t from its first grain failed | P1 144, P3 23, P4 262, P5 144, P6 144 |
| M3 | ★: right first only | P1 8, P3 1, P4 16, P6 8 |
| M6 | ★: the search settling one too high | P1 251, P3 68, P4 151, P5 378, P6 251 |
| M7 | blocks: a hen inside its run going the far way first | P1 56, P6 56 |
| M9 | blocks: a new hen starting at the first grain | P1 195, P3 182, P6 195 |
| M10 | blocks: the grains left unsorted | P1 205, P2 274, P3 166, P4 275, P6 205 |
| M13 | naive: the last split kept, not the least | P1 172, P3 214, P4 214, P6 172 |
| M14 | naive: the run's ends swapped | P1 322, P3 135, P6 322 |
| M16 | naive: the hens left unsorted | P1 103, P2 161, P3 101, P4 161, P6 103 |
| M18 | rec: the right-first reach not halved | P1 62, P6 62 |
| M19 | rec: the lower half searched without mid | P1 137, P3 100, P4 172, P5 214, P6 137 |
| M21 | rec: the walk stopping at the first hen with no grains left of it | P1 162, P3 137, P4 203, P5 1, P6 162 |
| M22 | iter: a hen right of the grains reaching t past itself | P1 165, P4 310, P5 165, P6 165 |
| M23 | iter: left first counted twice the way | P1 6, P3 1, P4 14, P6 6 |
| M26 | iter: the bound with the first hen's distance signed | P1 106, P3 106, P4 157, P6 106 |
| M27 | solution: a hen exactly t from its first grain failed | P1 167, P4 307, P5 167, P6 167 |
| M31 | solution: the search starting at 1 | P1 10, P5 10, P6 10 |

P1 and P6 kill all seventeen, P3 and P4 twelve each, P5 seven and P2
two. P2 sees only the edits that leave hens or grains unsorted (M10,
M16), since a sorted copy is the same in either order.

All thirty-one edits ran, and none crashed, looped, survived, or failed
differently under the two backends. Fourteen are not kept, and none
fails with the same counts as a kept edit. Six fail alike in three
pairs that would each have taken a place from an arm's own edits: left
first only in the ★ arm and the template (M2, M28), the hens left
unsorted in the same two (M5, M30), and a hen one too far from its
first grain let past in the rec and iter arms (M17, M24). The other
eight fail alone and are left out only for the three-per-arm limit.

Six edits were replaced before this run. A grain on the hen counted as
left of it, in the ★ arm and the template, is equivalent: at distance 0
both reaches come to h + t. The iter arm's hen out of reach skipped
rather than failed is equivalent too, since every later hen lies
further right and is out of reach as well. The iter arm's search taking
the upper middle never ends. The naive arm's run of one grain never
tried and its hen with no grains not carried leave the table's 2^62
sentinel as the answer, and P5's doubling overflows on it. Their places
went to M1, M27, M24, M26, M13 and M14.

## Verification

Every arm prints the same output as `grains.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.3 to 0.6 s under every lane (compile included where there is one),
except the naive arm, whose table over 150 by 150 grains takes 5.9 s
under `karac __mir-run` and 1.2 s under `karac __mir-llvm-asan`; the
differential takes 0.6 to 1.0 s, and 2.6 s under `karac __mir-run`.

## Benchmarks

The bench builds 20000 hens and 20000 grains at 0 to 10^9 once from its
own generator, then makes 60 passes, each moving 10 hens and 10 grains
the generator picks to new places and asking the least time again, and
folds every answer plus the pass into the checksum. It uses the ★ arm's
binary search and greedy test in all five languages, the sorts by
`sort` in Kāra and Rust, `qsort` in C, `sort.Slice` in Go and `sorted`
in Python. Every implementation prints `60 passes over 20000 hens and
20000 grains: checksum 334121156`, under both a `KARAC_AUTO_PAR=0` build
and a default one.

BENCHTAB
