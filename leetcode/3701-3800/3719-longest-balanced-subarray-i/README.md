# 3719. Longest Balanced Subarray I

Given an integer array `nums`, a
subarray is balanced if the number of
distinct even numbers in the subarray
is equal to the number of distinct odd
numbers. Return the length of the
longest balanced subarray.

```
nums = [2,5,4,3] -> 4
nums = [3,2,2,5,4] -> 5
nums = [1,2,3,2] -> 3
```

This is a public problem; the statement,
examples and constraints follow the
LeetCode problem. Constraints:
`1 <= nums.length <= 1500`,
`1 <= nums[i] <= 100000`. Each arm
takes `nums: ref Vec[i64]` and returns
`i64` (Solution as
`Solution.longest_balanced`, brute as
`longest_balanced_brute`). Outside the
constraints the empty array answers 0.

The traps are counting occurrences
instead of distinct values --
`[2, 2, 4, 1]` answers 2, not 4, since
the whole array holds two distinct
evens against one distinct odd -- and
assuming a balanced subarray always
exists: a single parity answers 0, and
no answer is ever 1, because a
balanced subarray needs at least one
distinct even and one distinct odd.
Duplicates are free length once their
value has been counted.

## Approaches

The star arm expands the right edge
from each left edge, keeping one `Set`
of the values seen in the window and
`diff`, the distinct-even count minus
the distinct-odd count; a value moves
`diff` only on its first appearance in
the window, and the window is balanced
exactly when `diff == 0`. Once
`n - left <= best` no later left edge
can beat `best`, so it stops early.
The Solution arm expands the same way
but keeps two sets, the distinct evens
and the distinct odds, and compares
their sizes -- no running difference
and no early stop. The brute arm
transcribes the definition: for every
subarray it recounts the distinct
values from scratch (a stamp table
indexed by value marks which subarray
last counted each value) and checks
the two counts, carrying no state
between subarrays. The differential
oracle precomputes `prev[i]`, the
previous index holding the same value,
and counts a position toward a
subarray exactly when `prev[i] < left`
-- no Set window, no two-set sizes, no
stamp recount.

| file | mechanism |
|---|---|
| `longest_balanced_subarray_i.kara` ★ | expand from each left edge; one Set + distinct even-minus-odd diff, early stop; `O(n^2)` |
| `longest_balanced_subarray_i_solution.kara` | expand from each left edge; two Sets (evens, odds), compare sizes; `O(n^2)` |
| `longest_balanced_subarray_i_brute.kara` | literal recount of every subarray from scratch via a value stamp table; `O(n^3)` |
| `differential.kara` | three arms against a previous-occurrence oracle; structured cases, every sequence of length <= 7 over 1..4, 40 big cases, 1000 random cases, n = 1500 scale cases |

Idiomatic probing notes. `Set[i64]`
with `Set.new()`, `insert`, `contains`
and `len()`, `Vec.filled(hi + 1, 0)`
stamp tables and `shown.join(" ")`
were probed with `karac check` and runs
and work as written; the kata needed no
workaround (classification: none for
the kata).

Mend probing notes. There is no `karac
mend` subcommand in the newest karac
(kara-wt-bugs-c, checked `--help`
2026-12-30); the mend loop here is
`karac check --output=json` plus
`karac fix` on copies of the star arm
in `/tmp` with likely user mistakes
introduced. Three mistakes were
introduced. (1) Python/Java `seen.add
(x)`: `error[E0236]: no method 'add' on
type 'Set': `add` is JavaScript's and
Java's; Kāra's is `insert`` -- fix
rewrote to `seen.insert(x)`, recheck
clean. (2) Python `len(nums)`:
`error[E0100]: undefined name 'len':
`len` is a method: `v.len()`` -- fix
applied 2 edits to `nums.len()`,
recheck clean. (3) Rust-style parity
`x.is_even()`: `error[E0236]: no method
'is_even' on type 'i64'` with no hint
and no machine-applicable fix --
`karac fix` reports `(no fixable
diagnostics ...)`, leaving the error
in place. That is the already-known
parity-sugar gap probed by katas 2495,
3432 and 3688 (Kāra has no `is_even`/
`is_odd` on `i64`, so arms write
`x % 2 == 0`), a duplicate, not a new
gap. No misleads (gaps filed: none;
duplicate: the `is_even` parity gap;
unfiled: none).

All three arms print the same 3 lines:
the structured cases `4 5 3 0 0 0 0 4
4 2 2 6 6 6 0 2 2 2 8 5 8 2 2 6`, a big
case of 40 arrays of length 100 with
values in 1..30 (LCG seed 3719; answers
range 58..100, 18 of them the whole
array) (`big case: checksum
770227391`), and 1000 random cases
(length 1..30, values in 1..12, seed
fresh) (`1000 random cases: checksum
426093468`).
`longest_balanced_subarray_i.py`
mirrors the ★ arm, byte-identical.

## Differential

| | property |
|---|---|
| P1 | the star arm agrees with the oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the answer is 0 or between 2 and n, and equals n (for n > 0) exactly when the whole array is distinct-balanced |
| P6 | the LeetCode examples and structured cases: 4, 5, 3, 0, 0, 0, 0, 4, 4, 2, 2, 6, 6, 6, 0, 2, 2, 2, 8, 5, 8, 2, 2, 6 |
| P7 | exhaustive sequences of length <= 7 over 1..4 (duplicates) |
| P8 | the 40 big cases fold to 770227391, 18 whole-array answers |
| P9 | the 1000 random cases fold to 426093468 |
| P10 | answer 0 occurs 69 times and whole-array answers 294 times in the random cases |
| P11 | the star arm is deterministic |
| P12-P14 | n = 1500: alternating 2, 1, ... and [2, 5, 4, 3] repeated 375 times answer 1500 (star and Solution); brute answers 200 on alternating n = 200 and 0 on 120 evens |

All 138,490 checks pass: `1000 cases:
checksum 426093468, 138490 checks
over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 40 cases
generated in the loop, each 500 values
in 1..100000, LCG seeded 3719
continuing across cases; generation is
inside the timed region. The wide value
range keeps almost every value
distinct, so the distinct-even minus
distinct-odd difference walks and the
early stop cannot fire until late
(answers range 144..496). Every
implementation prints `40 cases:
checksum 819606496`, verified on Kara
(`karac check` and the built binary),
Rust (with and without overflow
checks), C and Python. `bench.sh` is
generated by `scripts/new-bench.sh`;
Go untested, no Go toolchain here.

BENCHTAB

Measured whole-process medians 2026-12-30 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~3.6 at bench start, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 113 ms |
| Rust (`rustc -O`) | 117 ms |
| Rust (`rustc -O`, overflow-checks) | 110 ms |
| C (`clang -O3`) | 8 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.39 s |
