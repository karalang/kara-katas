# 3718. Smallest Missing Multiple of K

Given an integer array `nums` and an
integer `k`, return the smallest
positive multiple of `k` that is
missing from `nums`.

```
nums = [8,2,3,4,6], k = 2 -> 10
nums = [1,4,7,10,15], k = 5 -> 5
```

This is a public problem; the statement,
examples and constraints follow the
LeetCode problem. Constraints:
`1 <= nums.length <= 100`,
`1 <= nums[i] <= 100`, `1 <= k <= 100`.
Each arm takes `nums: ref Vec[i64]` and
`k: i64` and returns `i64` (Solution as
`Solution.smallest_missing_multiple`,
brute as `smallest_missing_multiple_brute`).
Outside the constraints the empty array
answers `k`.

The traps are starting at 0 -- divisible
by `k` but not positive -- and capping
the answer at 100 or at `max(nums)`:
`[100]` with `k = 100` answers 200, and
`1..100` with `k = 1` answers 101.
Non-multiples and duplicates never block
the walk, and at most `n + 1` multiples
need checking, since `nums` holds at
most `n` distinct multiples.

## Approaches

The star arm puts every value in a `Set`
and walks `k, 2k, 3k, ...` to the first
multiple the set does not contain. The
Solution arm sorts a copy and scans it
keeping `expect`, the smallest multiple
not yet seen, advancing it by `k`
whenever the scan meets it exactly. The
brute arm transcribes the definition:
try each multiple in order and rescan
the whole array with `nums.contains(m)`
for every candidate. The differential
oracle marks a boolean table by quotient
(`x / k` for each `x` divisible by `k`)
and answers `q * k` for the first
unmarked `q` -- no Set lookup, no
sort-and-scan, no contains rescan.

| file | mechanism |
|---|---|
| `smallest_missing_multiple_of_k.kara` ★ | Set of values; walk multiples to first missing; `O(n)` |
| `smallest_missing_multiple_of_k_solution.kara` | sort a copy; scan advancing `expect` on exact matches; `O(n log n)` |
| `smallest_missing_multiple_of_k_brute.kara` | literal `nums.contains(m)` rescan per candidate multiple; `O(n^2)` |
| `differential.kara` | three arms against a quotient-table oracle; structured cases, every subset of 1..8 × k 1..8, every sequence of length <= 4 over 1..4 × k 1..4, 200 big cases, 1000 random cases, n = 100 scale cases |

Idiomatic probing notes. `Set[i64]` with
`Set.new()`, `insert` and `contains`,
`nums.clone()` on a `ref Vec[i64]` with
`sorted.sort()`, `nums.contains(m)` on a
`ref Vec[i64]`, `Vec.filled(n + 1, false)`
quotient tables and `shown.join(" ")`
were probed with `karac check` and runs
and work as written; the kata needed no
workaround (classification: none).

Mend probing notes. There is no `karac
mend` subcommand in the newest karac
(kara-wt-bugs-a, checked `--help`
2026-12-30); the mend loop here is
`karac check --output=json` plus
`karac fix` on copies of the star arm in
`/tmp` with likely user mistakes
introduced. Three mistakes were
introduced. (1) Python/Java `seen.add
(*x)`: `error[E0236]: no method 'add' on
type 'Set': `add` is JavaScript's and
Java's; Kāra's is `insert`` -- fix
rewrote to `seen.insert(*x)`, recheck
clean. (2) Rust `HashSet[i64] =
HashSet::new()`: `error[E0001]:
`HashSet::new` is Rust's `::` path` --
fix applied 3 edits (the path and both
`HashSet` names to `Set`), recheck
clean. (3) Python `len(nums)`:
`error[E0100]: undefined name 'len':
`len` is a method: `v.len()`` -- fix
rewrote to `nums.len()`, recheck clean.
No misleads and no gaps: every
diagnostic was accurate and
machine-applicable (gaps filed: none;
duplicate: none; unfiled: none).

All three arms print the same 3 lines:
the structured cases `10 5 2 1 4 200 100
20 5 15 3 6 2 6 7 14 35 150 25 24`, a
big case of 200 arrays of length 100
with values in 1..100 and `k` in 1..100
(LCG seed 3718; answers range 2..200,
86 of them over 100) (`big case:
checksum 83486498`), and 1000 random
cases (length 1..20, values in 1..12,
`k` in 1..6, seed fresh) (`1000 random
cases: checksum 945344038`).
`smallest_missing_multiple_of_k.py`
mirrors the ★ arm, byte-identical.

## Differential

| | property |
|---|---|
| P1 | the star arm agrees with the oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the answer is a multiple of k, at least k, at most k(n+1), absent from nums, and k or preceded by a present multiple |
| P6 | the LeetCode examples and structured cases: 10, 5, 2, 1, 4, 200, 100, 20, 5, 15, 3, 6, 2, 6, 7, 14, 35, 150, 25, 24 |
| P7 | exhaustive subsets of 1..8 crossed with k = 1..8 |
| P8 | exhaustive sequences of length <= 4 over 1..4 crossed with k = 1..4 (duplicates) |
| P9 | the 200 big cases fold to 83486498, 86 answers over 100 |
| P10 | the 1000 random cases fold to 945344038 |
| P11 | answer == k occurs 454 times in the random cases |
| P12 | the star arm is deterministic |
| P13-P15 | n = 100: 1..100 with k = 1 answers 101 (all arms), evens 2..200 with k = 2 answer 202, a hundred copies of 100 with k = 100 answer 200 |

All 28,822 checks pass: `1000 cases:
checksum 945344038, 28822 checks
over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 6000 cases
generated in the loop, each 100 values
in 1..100 and a `k` in 1..20 drawn after
the values, LCG seeded 3718 continuing
across cases; generation is inside the
timed region. Every implementation
prints `6000 cases: checksum 68111055`,
verified on Kara (`karac check` and the
built binary), Rust (with and without
overflow checks), C and Python.
`bench.sh` is generated by
`scripts/new-bench.sh`; Go untested, no
Go toolchain here.

BENCHTAB

Measured whole-process medians 2026-12-30 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~2.1 at bench start, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 47 ms |
| Rust (`rustc -O`) | 44 ms |
| Rust (`rustc -O`, overflow-checks) | 45 ms |
| C (`clang -O3`) | 12 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.30 s |
