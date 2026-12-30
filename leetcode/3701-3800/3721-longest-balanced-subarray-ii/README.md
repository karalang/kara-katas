# 3721. Longest Balanced Subarray II

Given an integer array `nums`, return
the length of the longest subarray in
which the number of distinct even
values equals the number of distinct
odd values.

```
nums = [2,5,4,3] -> 4
nums = [3,2,2,5,4] -> 5
nums = [1,2,3,2] -> 3
```

This is a public problem; the statement,
examples and constraints follow the
LeetCode problem. Constraints:
`1 <= nums.length <= 100000`,
`1 <= nums[i] <= 100000`. Each arm
takes `nums: ref Vec[i64]` and returns
`i64` (Solution as
`Solution.longest_balanced_subarray`,
brute as
`longest_balanced_subarray_brute`).
Outside the constraints the empty array
answers 0.

The traps are counting occurrences
instead of distinct values -- `[1,1,2]`
answers 3, not 2 -- requiring an even
length, since duplicates make odd
lengths balanced, and answering 1 for
a single element: 1 distinct value of
one parity against 0 of the other is
not balanced, so an all-one-parity
array answers 0. The answer is never 1.

## Approaches

The star arm sweeps the right end `r`
and keeps, for every left end `l <= r`,
the balance `D(l)` = distinct odd
minus distinct even in `nums[l..=r]`.
When `r` advances to `x = nums[r]`
whose previous occurrence is at `prev`
(or -1), `x` is newly distinct exactly
for `prev < l <= r`, so `D` gains +1
on that interval if `x` is odd and -1
if `x` is even. A lazy segment tree
over the left ends stores each node's
minimum and maximum `D` under those
range adds, and the earliest `l` in
`[0, r]` with `D(l) = 0` -- descending
only into children whose `[min, max]`
still contains 0 -- gives the longest
balanced subarray ending at `r`. The
Solution arm expands the left end
leftwards from each `r` keeping two
sets of the distinct odd and even
values seen; it is `O(n^2)`, far too
slow at `n = 100000`, and is only run
at harness sizes. The brute arm
transcribes the definition: recount
every subarray from scratch with two
fresh sets. The differential oracle
shares no mechanism with any arm: it
copies each subarray, sorts the copy,
and counts distinct values of each
parity as runs of equal values.

| file | mechanism |
|---|---|
| `longest_balanced_subarray_ii.kara` ★ | lazy segment tree over left ends; last-occurrence range add +1 odd / -1 even, earliest zero balance; `O(n log n)` |
| `longest_balanced_subarray_ii_solution.kara` | expand left from each right end with distinct-odd / distinct-even sets; `O(n^2)`, harness sizes only |
| `longest_balanced_subarray_ii_brute.kara` | literal fresh-set recount of every subarray; `O(n^3)`, harness sizes only |
| `differential.kara` | three arms against a sort-and-count-runs oracle; structured cases, every subset of 1..10, every sequence of length <= 6 over 1..4, 40 big cases, 1000 random cases, n = 100000 scale cases (star) |

Idiomatic probing notes. Recursive
segment-tree helpers taking three
`mut ref Vec[i64]` arrays (min, max,
lazy), `Vec.filled(4 * n + 4, 0)`,
`Map[i64, i64]` with `Map.new()`,
`insert` and `get(x).unwrap_or(-1)`,
`Set[i64]` with `Set.new()`, `insert`
and `len()`, `sub.sort()` on a built
copy and `shown.join(" ")` were probed
with `karac check` and runs and work
as written; the kata needed no
workaround (classification: none).

Mend probing notes. There is no `karac
mend` subcommand in the newest karac
(kara-wt-bugs-c, checked `--help`
2026-12-30); the mend loop here is
`karac check --output=json` plus
`karac fix` on copies of the star arm
in `/tmp` with likely user mistakes
introduced. Three mistakes were
introduced. (1) Python `len(nums)`:
`error[E0100]: undefined name 'len':
`len` is a method: `v.len()`` -- fix
applied 2 edits rewriting it to
`nums.len()`, recheck clean. (2) Rust
`Map::new()`: `error[E0001]: `Map::new`
is Rust's `::` path -- Kāra writes a
path with `.`: `Map.new`` -- fix
applied 1 edit, recheck clean. (3) C /
Java / JavaScript ternary `x % 2 != 0
? 1 : -1`: `error[E0001]: `c ? a : b`
is the conditional operator of C, Java
and JavaScript: Kāra's `if` is an
expression, `if c { a } else { b }`` --
fix rewrote it to `if x % 2 != 0 { 1 }
else { -1 }`, recheck clean. No
misleads and no gaps: every diagnostic
was accurate and machine-applicable
(gaps filed: none; duplicate: none;
unfiled: none).

All three arms print the same 3 lines:
the structured cases `4 5 3 0 0 0 0 2 2
3 4 2 4 0 6 6 4 3 2 0 5 4 2`, a big
case of 40 arrays of length 48 with
values in 1..30 (LCG seed 3721;
answers range 25..48, 4 of them the
full 48) (`big case: checksum
647255682`), and 1000 random cases
(length 1..24, values in 1..8, seed
fresh) (`1000 random cases: checksum
383665698`).
`longest_balanced_subarray_ii.py`
mirrors the ★ arm, byte-identical.

## Differential

| | property |
|---|---|
| P1 | the star arm agrees with the oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the answer is 0 or at least 2, and at most n |
| P6 | the LeetCode examples and structured cases: 4, 5, 3, 0, 0, 0, 0, 2, 2, 3, 4, 2, 4, 0, 6, 6, 4, 3, 2, 0, 5, 4, 2 |
| P7 | exhaustive subsets of 1..10 |
| P8 | exhaustive sequences of length <= 6 over 1..4 (duplicates) |
| P9 | the 40 big cases fold to 647255682, 4 answers the full 48 |
| P10 | the 1000 random cases fold to 383665698 |
| P11 | answer == 0 occurs 71 times and answer == length 415 times in the random cases |
| P12 | the star arm is deterministic |
| P13-P17 | scale: star at n = 100000 alternating 1, 2 answers 100000, 1..100000 answers 100000, 50000 distinct odds answer 0; Solution at n = 2000 and brute at n = 300, both alternating, answer their full lengths |

All 46,321 checks pass: `1000 cases:
checksum 383665698, 46321 checks
over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 20 cases
generated in the loop, each 10000
values in 1..100000, LCG seeded 3721
continuing across cases; generation is
inside the timed region. Every
implementation prints `20 cases:
checksum 696307836`, verified on Kara
(`karac check` and the built binary),
Rust (with and without overflow
checks), C and Python. `bench.sh` is
generated by `scripts/new-bench.sh`;
Go untested, no Go toolchain here.

BENCHTAB

Measured whole-process medians 2026-12-30 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~3.6 at bench start, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 147 ms |
| Rust (`rustc -O`) | 150 ms |
| Rust (`rustc -O`, overflow-checks) | 154 ms |
| C (`clang -O3`) | 78 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 6.63 s |
