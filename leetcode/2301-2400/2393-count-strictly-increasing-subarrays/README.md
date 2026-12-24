# 2393. Count Strictly Increasing Subarrays

You are given an array `nums` consisting of **positive**
integers. Return the number of **subarrays** of `nums` that
are in **strictly increasing** order.

A subarray is a contiguous part of the array, and it is
strictly increasing if each element is greater than the one
before it. A single element counts: it has no pair that
could fail. Constraints: `1 <= nums.length <= 10^5`,
`1 <= nums[i] <= 10^6`, so an all-increasing array answers
about `5 * 10^9` and the count needs 64 bits.

```
nums = [1,3,5,4,4,6]  ->  10
nums = [1,2,3,4,5]    ->  15
```

In the first, the runs are `[1,3,5]`, `[4]` and `[4,6]` --
note the equal `4,4` pair breaks the run, because the
increase must be strict. A maximal run of length `L`
contains `L * (L + 1) / 2` subarrays, all strictly
increasing, and no strictly increasing subarray can cross a
break, so the answer is `6 + 1 + 3 = 10`. In the second the
whole array is one run of length 5, giving `5 * 6 / 2 = 15`:
every subarray qualifies.

Counting by right end is the same fact in scan form. Let
`run` be the length of the strictly increasing run ending at
the current element. That is also exactly how many strictly
increasing subarrays end there, since the start can be any
position inside the run. An element greater than its
predecessor extends the run by one; a drop or an equal
neighbour resets it to 1, the singleton. Adding `run` at
every position counts each subarray once, at its right end.

Each arm is `fn count_subarrays(nums: Vec[i64]) -> i64` (the
solution arm as `Solution.count_subarrays`; the brute arm as
`count_subarrays_brute`). The empty array, outside the
stated constraints, returns 0 in all three arms so they
agree on it too.

## Approaches

| file | mechanism |
|---|---|
| `count_subarrays.kara` ★ | one scan adding the length of the increasing run ending at each position, previous element carried as an `Option[i64]`. O(n) |
| `count_subarrays_solution.kara` | the Solution template's arm: maximal runs closed at each break, each contributing its triangular number `L * (L + 1) / 2`, last run flushed after the loop. O(n) |
| `count_subarrays_brute.kara` | enumerate every `nums[l..=r]` and check it literally pair by pair; no run structure assumed. O(n^3), harness keeps n <= 12 |
| `differential.kara` | the three arms against a break-prefix oracle (a subarray counts iff no break position lies inside it), seven more properties |

Probing notes: the idiomatic forms all work as written --
the previous element as `Option[i64]` matched with a guard
(`Some(p) if x > p => run + 1`, `_ => 1`) while iterating
`nums.iter()`, a `Vec[i64]` literal passed straight where
one is expected, `nums.clone()` then `push` for the
append/prepend properties, and `Vec.filled(n + 1, 0)` for
the oracle's prefix table. No language gap had to be worked
around in any arm.

The three arms print the same 3 lines: the examples above
plus a singleton, an equal pair, a decreasing triple, two
short runs, an equal pair inside a climb, a full descent,
two runs of three, a long run after a drop, all equal, runs
of 1/3/3, the empty array, a lone maximum value and a jump
to it (`10 15 1 2 3 6 6 5 12 16 4 13 0 1 3`); every array of
length 0..7 over `{1, 2, 3}` (`big sweep: 3280 combos,
27886 subarrays in all, checksum 453340447`); and 2000
random cases from the LCG (1..12 elements, values 1..5, so
equal neighbours and drops are frequent) (`2000 random
cases: 17891 subarrays in all, checksum 894848211`). Every
checksum folds in the answer via
`(check * 131 + got) % 1000000007`.
`count_subarrays.py` mirrors the ★ arm, and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
break-prefix oracle. 1500 random cases from the harness
recipe.

| | property |
|---|---|
| P1 | the three arms equal the break-prefix oracle |
| P2 | bounds: at least the n singletons, at most all n(n+1)/2 subarrays |
| P3 | an order-preserving affine map (x -> 3x + 7) changes nothing |
| P4 | appending an equal neighbour adds exactly 1 |
| P5 | prepending an equal neighbour adds exactly 1 |
| P6 | a fully increasing array of length n gives n(n+1)/2 |
| P7 | raising the last element by 1000 raises the answer by between 0 and n - 1 |
| P8 | the arms agree |

All 16,500 checks pass: `1500 cases: checksum 684173318,
16500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 2000 random cases from the LCG
(1..1000 elements each, values 1..32768). Every
implementation prints `2000 random cases: checksum
130474680`.

BENCHTAB

Measured by hand under the build lock (load average about
1.1-1.7 from sibling kata work; mins in parentheses),
medians of 15 runs after warmup: Kāra 10.3 ms (min 9.6 ms),
Rust 5.8 ms (min 5.4 ms; 11.1 ms with overflow checks on,
where the LCG multiply pays for the checks), C 3.5 ms (min
3.4 ms; its array is a fixed stack buffer where the others
allocate a vector per case), and Python 516 ms (min
460 ms, median of 5 after warmup). Generation is inside
the timed region for every implementation, so these numbers
are as much about building a million-element workload as
about the scan itself. The Go mirror is written but
untested -- no Go toolchain on this machine.
