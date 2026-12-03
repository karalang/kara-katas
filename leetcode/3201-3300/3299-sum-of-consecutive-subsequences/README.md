# 3299. Sum of Consecutive Subsequences

We call an array `arr` of length `n` consecutive if either `arr[i] -
arr[i - 1] == 1` for all `1 <= i < n`, or `arr[i] - arr[i - 1] == -1`
for all `1 <= i < n`. The value of an array is the sum of its elements.
Given an array of integers `nums`, return the sum of the values of all
consecutive non-empty subsequences. Since the answer may be very large,
return it modulo `10^9 + 7`. An array of length 1 is also considered
consecutive.

```
nums = [1,2]      ->  6
nums = [1,4,2,3]  ->  31
```

**Constraints:** `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^5`.

## Approaches

A consecutive subsequence is a run of values going up by 1 at every
step, or down by 1 at every step. A run going up that ends at a value
`x` is a run ending at `x - 1` and earlier in `nums`, extended, or `x`
alone; so per value, how many runs end there and their sum is enough.
A single value is a run both ways and is counted once.

| file | mechanism |
|---|---|
| `consecutive.kara` ★ | one pass per direction, a count and a sum per value in two `Vec`s; each `x` extends the runs at `x - step` and starts its own; the single values come off at the end. O(n + max) |
| `consecutive_map.kara` | both directions in one pass, each a `Map` from a value to (how many runs end there, their sum), read and written only by key. O(n) expected |
| `consecutive_through.kara` | each value's share: the runs through index `i` are (runs that end at `i`) times (runs that start at `i`), from a pass left to right and one right to left; `x` times that, both directions, less one for `x` alone. O(n + max) |
| `consecutive_levels.kara` | value by value instead of index by index: each value's indices in a list, the values swept up and then down, and the runs ending at an index from prefix sums over the previous value's list, cut by `partition_point`. O(n log n + max) |
| `consecutive_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `HashMap` count and sum per value for each direction; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (one value, a run going down, and two equal values, which make no
run of two), on one line; 100000 values, the constraints' most, drawn
from 1 to 100000, from 1 to 10, and 1 to 100000 in order, on one line;
then 2000 random arrays of 1 to 8 values from 1 to 5, folded into a sum
and a checksum. `consecutive.py` mirrors the ★ arm, and its output is
byte-identical.

```
[6, 31, 5, 20, 4]
[966365709, 660720435, 497683716]
2000 random arrays: value sum 82803, checksum 63390129
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every non-empty subsequence of `nums`, one bit of a mask
per index, kept when each step is +1 throughout or -1 throughout, its
values summed. It draws 2000 random arrays of 1 to 10 values from 1 to
6, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | at least the sum of the values, each a run of its own |
| P3 | `nums` reversed: the same answer |
| P4 | 100 appended, which no other value is next to: 100 more |
| P5 | the last value dropped: no more |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, value sum 139335: checksum 653153887, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same arrays, over every subsequence, gives the
same sum and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: both passes going up | P1 1385, P3 1385, P6 1385 |
| M2 | ★: x starting no run of its own | P1 2000, P4 2000, P5 1813, P6 2000 |
| M3 | map: runs going down looked up at x - 1 | P1 1385, P3 1385, P6 1385 |
| M4 | map: x alone counted twice | P1 2000, P4 2000, P6 2000 |
| M5 | through: the runs going down that end at i read at x - 1 | P1 1428, P3 1385, P6 1428 |
| M6 | through: two taken off for x alone, not one | P1 2000, P2 771, P4 2000, P6 2000 |
| M7 | levels: every index of the value before counted, later ones too | P1 1479, P6 1479 |
| M8 | levels: the value added once, not once per run | P1 1479, P3 1286, P6 1479 |
| M9 | solution: the single values never taken off | P1 2000, P4 2000, P6 2000 |
| M10 | solution: x's own run left out of the sum | P1 2000, P2 445, P3 1286, P4 2000, P5 713, P6 2000 |

## Benchmarks

The bench runs the ★ arm on 30 arrays of 100000 values, the
constraints' most, from 1 to 1000, all drawn before any is answered, in
all five languages. Every implementation prints `30 arrays of 100000
values: value sum 18621798117, checksum 955431654`.

BENCHTAB

## Verification

All five arms print the same output as `consecutive.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`589daf022a`.

## Writing it

Three arms of my own checked clean as written: `for step in [1, -1]`
over an array literal, `count[x - step]` with a negative step, a
`Map[i64, (i64, i64)]` read by `up.get(x - 1).unwrap_or((0, 0))`
destructured into a tuple and written by `up[x] = (..)`, and a top-level
`const MOD`. The levels arm wrote `let before = spots[v - step];`, and
the check refused it (E_INDEX_MOVE_NON_COPY: a `Vec[i64]` cannot move
out of an index); `karac fix` made it `let before = ref spots[v -
step];`, since the binding is only read.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 34 fixes; a second run found nothing left. The `use
std::collections::HashMap;` line gave way to `struct Solution {}`;
`Vec<i32>` became `Vec[i32]`; `HashMap<i32, i64>` and `HashMap::new()`
became `Map[i32, i64]` and `Map.new()`; both `for &x in &nums` became
`for x in ref nums`; `cnt.get(&(x - d)).unwrap_or(&0)` became
`cnt.get(x - d).unwrap_or(0)`, keeping the `*` in front; both `x as i64`
were dropped, the `i32` meeting an `i64` as it is; and in the glue
`&Vec<i64>` became `ref Vec[i64]`, `|&v|` lost its `&`, `Solution::`
became `Solution.` and the closing `as i64` was dropped. The `const MOD:
i64 = 1_000_000_007;` inside the method, `for d in [1i32, -1]`,
`cnt.entry(x).or_insert(0)` written through `*e = (*e + nc) % MOD`, and
`ans as i32` passed as written.
