# 3736. Minimum Moves to Equal Array Elements III

Given an integer array `nums`, in one
move you may increase the value of any
single element `nums[i]` by 1. Return
the minimum total number of moves
required so that all elements in `nums`
become equal.

```
nums = [2,1,3] -> 3
nums = [4,4,5] -> 2
```

This is a public problem; the
statement, examples and constraints
follow the LeetCode problem (examples
verified by web search against the
published statement, 2027-01-02; the
problem has exactly these two
examples). Constraints:
`1 <= nums.length <= 100`,
`1 <= nums[i] <= 100`, so the answer is
at most `99 * 99 = 9801`. Each arm
takes `nums: ref Vec[i64]` and returns
`i64` (Solution as `Solution.min_moves`,
brute as `min_moves_brute`). Outside
the constraints the empty array answers
0 in every arm.

The traps are aiming at the minimum or
the mean instead of the maximum --
elements above the target cannot come
down, so `[1,1,100]` answers 198, not
anything near the mean -- and counting
one move per element below the maximum
rather than the size of its gap:
`[1,100]` answers 99, not 1. Only
increases are allowed, so the common
final value cannot be below the current
maximum, and raising every element to
exactly the maximum is attainable, so
it is optimal.

## Approaches

The star arm is the closed form
`max * n - sum`, with the maximum and
sum read off iterator chains. The
Solution arm is a rising ceiling in one
left-to-right pass: the ceiling is the
largest value seen so far and `moves`
is the cost of raising everything seen
so far to it; an element at or below
the ceiling adds its own gap, while a
new maximum raises the ceiling and
every element already seen must climb
the extra height, so `moves` grows by
`(x - ceiling) * seen`. The brute arm
transcribes the definition literally:
copy `nums`, then play the moves one at
a time, each move finding a smallest
element and increasing it by exactly 1
until the smallest equals the largest
(which never changes, so it is read
once). The differential oracle tries
every candidate final value from the
minimum to two above the maximum,
rejects targets below any element as
unreachable by increases alone, costs a
feasible target by summing the positive
gaps, and keeps the cheapest -- no
closed form, no rising ceiling, no
single-move simulation.

| file | mechanism |
|---|---|
| `minimum_moves_to_equal_array_elements_iii.kara` ★ | closed form `max * n - sum` over `iter().max()` / `iter().sum()`; `O(n)` |
| `minimum_moves_to_equal_array_elements_iii_solution.kara` | rising ceiling, one pass, new maximum charges `(x - ceiling) * seen`; `O(n)` time, `O(1)` space |
| `minimum_moves_to_equal_array_elements_iii_brute.kara` | literal single-move simulation on a copy, smallest element incremented by 1 per move; `O(moves * n)` |
| `differential.kara` | three arms against a try-every-target oracle; structured cases, exhaustive arrays of length <= 6 over {1,2,3} and length <= 5 over {1,50,100}, 200 big cases, 1000 random cases with metamorphic transforms, `n = 100` scale cases |

Idiomatic probing notes.
`nums.iter().max().unwrap()`
(dereferenced), `nums.iter().sum()`,
`nums.is_empty()`, a `Vec[Vec[i64]]` of
literal harness cases (including an
empty inner array) passed element-wise
to a `ref` parameter, `shown.join(" ")`,
struct `Solution {}` with
`impl Solution`, building a copy by a
push loop and `work[lo] += 1` indexed
mutation were probed with `karac check`
and runs and work as written. The kata
needed no workaround (classification:
none).

Mend probing notes. There is no `karac
mend` subcommand in this karac
(kara-wt-kata, checked `--help`
2027-01-02); the mend loop here is
`karac check --output=json` plus
`karac fix` on copies of the star arm
in `/tmp` with likely user mistakes
introduced. Three probes were run.
(1) The Python spelling
`max(nums) * len(nums) - sum(nums)`:
`error[E0100]: undefined name 'len':
'len' is a method: 'v.len()'` and the
same for `'sum'` (`'v.iter().sum()'`),
both with machine-applicable edits;
`karac fix` applied 5 fixes over its
passes -- the `max(nums)` rewrite to
`nums.iter().max().unwrap()` surfaced
only after the first pass -- and the
repaired file checks and runs,
answering 3 on `[2,1,3]`. (2) A
hand-rolled loop with the JavaScript
spelling `mx * nums.length - total`:
`for x in nums` over the `ref Vec[i64]`
checks as written, and the one error
is `error[E0201]: no field 'length' on
a collection: '.length' is
JavaScript's, Java's, C#'s or
Kotlin's; Kāra's is the method
'.len()'`, with a machine-applicable
fix; after `karac fix` the file checks
and runs. (3) Forgetting the unwrap,
`let mx = nums.iter().max();` then
`mx * nums.len() - ...`:
`error[E0208]: type 'Option[ref i64]'
does not implement trait Mul` -- the
type is named accurately, but nothing
suggests `.unwrap()` (safe here behind
the `is_empty` guard) or matching on
the `Option`, and `karac fix` reports
no fixable diagnostics. (The
neighbouring variant with the unwrap
kept but the dereference dropped,
`mx * nums.len()` on the `ref i64`,
checks and runs as written.) Unfiled
actionable gap candidate: an arithmetic
operation on an `Option[T]` should
suggest unwrapping or matching on it
(the bare-return position already does,
per kata 3683's mend notes),
ideally as a machine-applicable fix
when an emptiness guard makes the
unwrap safe. Gaps filed: none;
duplicate: none found in the
3701-3800 kata READMEs; unfiled: the `Option`
arithmetic hint candidate in (3).

All three arms print the same 3 lines:
the structured cases `3 2 0 0 0 99 99 6
6 198 99 0 1 100 30 0 2 3 99 1`, a big
case of 200 generated arrays of length
100 with values in 1..100 (LCG seed
3736; answers range 3727..5656) (`big
case: checksum 80529926`), and 1000
random cases (length 1..12, values
1..20, seed fresh; 82 of length 1, 68
of length 12, 88 answering 0, largest
answer 161) (`1000 random cases:
checksum 951263497`). The checksum fold
is `((check * 131 + ans) % 1000000007 +
1000000007) % 1000000007`, so every
language agrees.
`minimum_moves_to_equal_array_elements_iii.py`
mirrors the ★ arm, byte-identical.

## Differential

| | property |
|---|---|
| P1 | the star arm agrees with the oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | `0 <= answer <= (max - min) * (n - 1)`, and the answer is 0 exactly when all elements are equal |
| P6 | the LeetCode examples and structured cases: 3, 2, 0, 0, 0, 99, 99, 6, 6, 198, 99, 0, 1, 100, 30, 0, 2, 3, 99, 1 |
| P7 | every array of length <= 6 over {1, 2, 3} (1092 arrays) and every array of length <= 5 over {1, 50, 100} (363 arrays) |
| P8 | the 200 big cases fold to 80529926, answers ranging 3727..5656 |
| P9 | the 1000 random cases fold to 951263497 |
| P10 | 88 of the random answers are 0 and the largest is 161 |
| P11 | the star arm is deterministic, and metamorphic transforms hold on every random case: appending a copy of the maximum or shifting every value by 7 leaves the answer unchanged, doubling every value doubles it, appending a new maximum 10 above the old adds 10 per existing element |
| P12-P15 | `n = 100` scale: 99 ones under one 100 answer the maximum possible 9801 (star), 100 hundreds answer 0 (Solution), 50 ones and 50 hundreds answer 4950 (brute), 1..100 answers 4950 (oracle through `check_case`) |

All 21,084 checks pass: `1000 cases:
checksum 951263497, 21084 checks over
3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 1000 cases
generated in the loop, each an array of
length 5000 with values in 1..100, LCG
seeded 3736 continuing across cases;
generation is inside the timed region.
Length 5000 is deliberately beyond the
`n <= 100` constraint, for timing: at
constraint scale the closed form is too
fast to measure. Every implementation
prints `1000 cases: checksum
124803522`, verified on Kara
(`karac check`, `karac run` and a
`--release` build), Rust (with and
without overflow checks), C and
Python. `bench.sh` is generated by
`scripts/new-bench.sh`; Go untested, no
Go toolchain here.

BENCHTAB

Measured whole-process medians (kara-build.sh lock, KARAC_AUTO_PAR=0, warmup + median of 5, Python median of 3, load ~1.0; relative only, sinks identical kara/rust/rust-overflow/c/python; Go untested, no Go toolchain):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 24 ms |
| Rust (`rustc -O`) | 20 ms |
| Rust (`rustc -O`, overflow-checks) | 24 ms |
| C (`clang -O3`) | 28 ms |
| Go (seq) | untested |
| Python 3 | 1.47 s |
