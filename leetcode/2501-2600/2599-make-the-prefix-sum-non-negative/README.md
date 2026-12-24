# 2599. Make the Prefix Sum Non-negative

You are given a 0-indexed integer array `nums`. In one
operation you can pick any element of `nums` and move
it to the end of the array. The prefix sum array of
`nums` is the array whose `i`-th entry is the sum of
`nums[0]` through `nums[i]`. Return the minimum number
of operations after which the prefix sum array
contains no negative integers. The test cases are
generated such that it is always possible -- which
amounts to the total of `nums` being non-negative,
since the last prefix sum is the total whatever order
the elements end in.

Constraints: `1 <= nums.length <= 10^5`,
`-10^9 <= nums[i] <= 10^9`.

```
nums = [2, 3, -5, 4]   ->  0
  prefix sums [2, 5, 0, 4], already non-negative
nums = [3, -5, -2, 6]  ->  1
  move the -5 to the end: [3, -2, 6, -5],
  prefix sums [3, 1, 7, 2]
```

Moving an element to the end only helps if it is
negative, and the most negative element seen so far
helps most: deferring it lifts the current prefix sum
by the largest amount any single operation can, and
every later prefix gains the same amount, so no other
first deferral can lead to fewer operations. Deferred
negatives can sit at the end in any order, because a
prefix inside that tail is the total minus the
deferred negatives not yet added back, hence at least
the total, which is non-negative by the guarantee.

Each arm is `make_pref_sum_non_negative(nums)` taking
a `Slice[i64]` and returning the operation count as
`i64`; the Solution arm keeps LeetCode's Rust
template shape (`Vec[i32]` in, `i32` out) behind that
wrapper, its prefix sum in `i64` because `10^5`
elements of `10^9` overflow `i32`.

## Approaches

| file | mechanism |
|---|---|
| `prefix_nonneg.kara` ★ | one scan keeping the prefix sum of the elements not deferred, every negative seen pushed on a min-heap (`PriorityQueue.new()`, smallest first); when the sum dips below 0 the most negative element seen is popped back out of the sum and counted as one operation. O(n log n) |
| `prefix_nonneg_solution.kara` | the Solution template's arm: the same greedy, but the negatives seen are counted in a `SortedMap[value, count]`, so the most negative is the first entry the iterator yields; deferring it decrements the count, removing the entry when it runs out. O(n log n) |
| `prefix_nonneg_brute.kara` | every subset of positions to defer, read as a bitmask and tried literally: kept elements walked in original order, then deferred ones in theirs, the running sum checked at every step, smallest working mask kept. Restricting deferred elements to their relative order loses nothing (dropping non-negatives from any moved set keeps kept prefixes non-negative, and an all-negative tail in any order stays at or above the total). Small arrays only, O(2^n * n) |
| `differential.kara` | the three arms against a breadth-first search over orderings, six more properties |

Probing notes: the idiomatic forms all work as
written -- `PriorityQueue.new()` pops the smallest
element first (`max_first()` is the opposite order,
which this problem does not want), `pop()` returning
an `Option` taken with `unwrap()`,
`negatives.entry(x).or_insert(0)` counted up in place
in the `SortedMap`, the most negative entry read as
`negatives.iter().next()`, then `remove(value)` or
`insert(value, count - 1)` to spend one copy of it,
the harness closure `(0..n).map(|_| wide_random(mut
seed) % ...).collect()` capturing the `mut ref` seed,
`loop { ... break drawn; }` carrying the accepted
bench array out of the rejection loop, and `Set`
membership for the differential's visited orderings.
One checker correction, with the fix named: `i32`
widens to `i64` implicitly, so the explicit `as i64`
casts first written in the Solution arm were flagged
`lossless_cast` and removed. No feature gap found;
nothing here needs a ledger row. One generation trap
worth recording: two LCG draws give 30 bits, and
taking that modulo `2 * 10^9 + 1` leaves almost every
value negative, so a redraw-until-non-negative-total
harness at spread `10^9` effectively never accepts;
the harness therefore builds each value from three
15-bit draws (45 bits) before the modulo, in every
file including the Python mirror and the bench.

The harness generation is identical in every arm and
in `prefix_nonneg.py`: the LCG
`seed = (seed * 1103515245 + 12345) % 2147483648`
returning `seed / 65536`, seeded with 2599, values
built from three draws as above, and every generated
array redrawn whole until its total is non-negative,
as the statement guarantees. Answers fold into a
checksum by `(check * 131 + got) % 1000000007`.

The three arms print the same 4 lines: the two public
examples and seven more fixed cases (a lone 0, two
negatives before the positive that pays for them, a
prefix sum landing exactly on 0, the constraint
extremes `-10^9` before `10^9`, three negatives to
defer, a total of exactly 0, and the most negative
element not the first negative seen)
(`[2, 3, -5, 4] -> 0; [3, -5, -2, 6] -> 1; [0] -> 0;
[-1, -2, 3] -> 2; [5, -5] -> 0; [-1000000000,
1000000000] -> 1; [-5, -4, -3, 20] -> 3; [1, -2, 1]
-> 1; [4, -1, -4, 2] -> 1`); every array of 6 numbers
from -2 to 2 with a non-negative total, counted in
base 5 (`big sweep: 8688 arrays of 6 numbers from -2
to 2 with non-negative total, total 4973, checksum
832566239`); 2000 random arrays of 1 to 12 numbers
from -10 to 10 (`2000 random arrays, length up to 12,
values within 10: total 1346, checksum 226323658`);
and 20 random arrays of 14 numbers from -10^9 to
10^9 (`20 random arrays, length up to 14, values
within 1000000000: total 22, checksum 438382621`).
The random lengths stay within the brute arm's reach;
constraint-length arrays are exercised by the bench.
`prefix_nonneg.py` mirrors the ★ arm, and its output
is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and
a literal oracle: a breadth-first search over
orderings of the positions, one operation moving any
element to the end, the first level at which an
ordering's prefix sums are all non-negative being the
answer -- the statement with no greedy and no subset
restriction in it. 400 random arrays of 1 to 7 numbers
from -6 to 6 with a non-negative total, drawn with
the harness recipe before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the answer is 0 exactly when the array as given already has non-negative prefix sums |
| P3 | the answer is at most the number of negative elements |
| P4 | a positive element appended changes nothing |
| P5 | every element tripled: the same answer |
| P6 | a shield of the sum of absolute values prepended makes the answer 0 |
| P7 | the three arms agree |

All 8,400 checks pass: `400 arrays, total 190:
checksum 666480934, 8400 checks over 3 arms: 0
failures`.

## Benchmarks

The bench runs the ★ arm on 10 random cases of
100000 numbers from -10^9 to 10^9, each case redrawn
whole from the LCG until its total is non-negative,
the answers folded into the checksum by
`(check * 131 + got) % 1000000007`. Every
implementation prints `10 random cases of 100000
numbers: checksum 321322646`; that sink was verified
identical across the Kara (both `__mir-run` and a
`karac build --release` binary), Rust, C and Python
mirrors. Generation is inside the timed region for
every implementation, rejection redraws included, so
the numbers are as much about building the workload
from the LCG as about the heap. BENCHTAB

Measured by hand under the build lock (1-minute load average about 2.1
at the start and 2.0 at the end, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians of 5 whole-
process runs: Kara 40 ms, Rust 40 ms (40 ms with overflow checks on), C
37 ms, and Python 3.69 s (median of 3). The sink above was verified
identical across the Kara, Rust, C and Python mirrors.

The Go mirror is written but untested -- no Go
toolchain on this machine.
