# 3712. Sum of Elements With Frequency Divisible by K

You are given an integer array `nums` and
an integer `k`. Return the sum of all
elements in `nums` whose frequency is
divisible by `k`, or 0 if there are no
such elements. A qualifying element is
counted as many times as it appears.

```
nums = [1,2,2,3,3,3,3,4], k = 2 -> 16
nums = [1,2,3,4,5], k = 2 -> 0
nums = [4,4,4,1,2,3], k = 3 -> 12
```

This is a public problem; the statement,
examples and constraints follow the
LeetCode problem. Constraints:
`1 <= nums.length <= 100`,
`1 <= nums[i] <= 100`, `1 <= k <= 100`.
Each arm takes `nums: ref Vec[i64]` and
`k: i64` and returns `i64` (Solution as
`Solution.sum_divisible_by_k`, brute as
`sum_divisible_by_k_brute`). Outside the
constraints the empty array and `k <= 0`
answer 0.

The trap is counting a qualifying value
once instead of once per occurrence: the
first example is `2 + 2 + 3 + 3 + 3 + 3 =
16`, not `2 + 3 = 5`.

## Approaches

The star arm counts frequencies in a
`Map`, then sums `value * freq` over
frequencies divisible by `k`; map walk
order is irrelevant because the sum is
commutative. The Solution arm sorts a
copy and walks runs of equal values. The
brute arm recounts each element's
frequency by a full scan and adds the
element itself when it qualifies, which is
what makes it count per occurrence. The
differential oracle counts by divide and
conquer, merging sorted `(value, count)`
lists from each half -- no hash map, no
sorting of the values, no recount.

| file | mechanism |
|---|---|
| `sum_divisible_by_k.kara` ★ | `Map` frequency count, then `value * freq` aggregation; `O(n)` |
| `sum_divisible_by_k_solution.kara` | sort a copy, walk equal-value runs; `O(n log n)` |
| `sum_divisible_by_k_brute.kara` | per-element full recount, add per occurrence; `O(n^2)` |
| `differential.kara` | three arms against a merge-count oracle; structured cases, every array of length <= 6 over {1,2,3} at k in 1..3, 200 big cases, 1000 random cases, n = 100 scale cases |

Idiomatic probing notes. `Map[i64, i64]`
with `counts[x] = counts.get(x)
.unwrap_or(0) + 1`, iterating
`counts.iter()` reading `e.0`/`e.1`,
copying by push plus `sort()`, recursion
merging `Vec[Vec[i64]]` count lists with
`.clone()` on elements, and
`shown.join(" ")` were probed with
`karac check` and runs and work as
written. No gaps in the kata itself
(classification: none).

Mend probing notes. There is no `karac
mend` subcommand in the newest karac
(kara-wt-bugs-a, checked `--help`
2026-12-30); the mend loop here is
`karac check --output=json` plus
`karac fix` on copies of the star arm
with likely user mistakes introduced.
Three mistakes were introduced into
copies of the star arm. (1) Python
`counts.get(*x, 0)` for
`counts.get(*x).unwrap_or(0)`:
`error[E0202]: a map's `get` takes the
key alone and returns an `Option`;
Python's `d.get(k, default)` is Kāra's
`d.get(k) ?? default`` -- fix rewrote it
to `get(*x).unwrap_or(0)`, recheck clean.
(2) Rust `HashMap::new()` for `Map.new()`:
`error[E0001]: `HashMap::new` is Rust's
`::` path` -- fix applied two edits
(path and name, landing on `Map.new()`),
recheck clean. (3) Python tuple indexing
`e[1]` for `e.1` on a map-iteration pair:
`error[E0275]: '(ref i64, ref i64)' does
not support indexing with []`, with help
listing indexable types but never
mentioning `e.1`, and no
machine-applicable fix. That is an
unfiled actionable diagnostics gap: a
prepared ledger row is in
`~/workspace/kara-coding/ledger-kata-gaps-3710-3713.jsonl`
(deduped; nearest ledger rows are parse
issues, not this), so the gap statement
is **unfiled, row prepared**.

All three arms print the same 3 lines:
the structured cases `16 0 12 5 0 0 28 28
0 12 200 9 50 36`, a big case of 200
cases at the length ceiling (`n = 100`,
values in 1..100, `k` in 1..10, LCG seed
3712) (`big case: checksum 708811150`),
and 1000 random cases (`n` in 1..30,
values in 1..10, `k` in 1..5, seed fresh)
(`1000 random cases: checksum
900384212`). `sum_divisible_by_k.py`
mirrors the ★ arm, byte-identical.

## Differential

| | property |
|---|---|
| P1 | the star arm agrees with the oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the answer is between 0 and the array sum |
| P6 | the LeetCode examples and structured cases: 16, 0, 12, 5, 0, 0, 28, 28, 0, 12, 200, 9, 50, 36 |
| P7 | exhaustive arrays of length <= 6 over {1,2,3}, k in 1..3; k = 1 answers the whole sum |
| P8 | the 200 big cases fold to 708811150 |
| P9 | the 1000 random cases fold to 900384212 |
| P10 | zero answers (356) and k = 1 cases (211) occur in those counts |
| P11 | the star arm is deterministic |
| P12-P13 | constraint scale n = 100: a hundred 100s answer 10000 at k = 10 and 0 at k = 3, all arms |

All 24,588 checks pass: `1000 cases:
checksum 900384212, 24588 checks over 3
arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 2000 cases
generated in the loop, each 2000 values
in 1..100 with `k` in 1..10 drawn after
the values, LCG seeded 3712 continuing
across cases; generation is inside the
timed region. Every implementation prints
`2000 cases: checksum 531809316`, verified
on Kara (`karac check` and the built
binary), Rust (with and without overflow
checks), C and Python. `bench.sh` is
generated by `scripts/new-bench.sh`; Go
untested, no Go toolchain here.

BENCHTAB

Measured whole-process medians 2026-12-30 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load elevated at bench start, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 335 ms |
| Rust (`rustc -O`) | 96 ms |
| Rust (`rustc -O`, overflow-checks) | 98 ms |
| C (`clang -O3`) | 40 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.70 s |
