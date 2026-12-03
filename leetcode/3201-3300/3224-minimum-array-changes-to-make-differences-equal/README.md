# 3224. Minimum Array Changes to Make Differences Equal

You are given an integer array `nums` of size `n` where `n` is
**even**, and an integer `k`. You can perform some changes on the
array, where in one change you can replace **any** element in the array
with **any** integer in the range from `0` to `k`. You need to perform
some changes (possibly none) such that the final array satisfies the
following condition: there exists an integer `X` such that
`abs(a[i] - a[n - i - 1]) = X` for all `0 <= i < n`. Return the
**minimum** number of changes required to satisfy the above condition.

```
nums = [1, 0, 1, 2, 4, 3],        k = 4  ->  2
nums = [0, 1, 2, 3, 3, 6, 5, 4],  k = 6  ->  2
```

**Constraints:** `2 <= n == nums.length <= 10^5`, `n` is even,
`0 <= nums[i] <= k <= 10^5`.

## Approaches

Take each mirrored pair as `(a, b)` with `a <= b`. It costs nothing
when `X = b - a`; one change reaches any `X` up to `max(b, k - a)`, by
moving `a` to 0 or `b` to `k`; any larger `X` needs both changed.

| file | mechanism |
|---|---|
| `changes.kara` ★ | a difference array over `X`: each pair adds its cost as four steps, and a running sum over `0..=k` finds the cheapest `X`. O(n + k) |
| `changes_counts.kara` | two count arrays, pairs by gap and pairs by reach; `X` priced as the pairs not at `X` plus the reaches below it, kept as a running sum. O(n + k) |
| `changes_search.kara` | only 0 or a gap some pair has can be best, since the second part of the price only grows with `X`; gaps counted in a `Map`, reaches sorted, and each candidate priced with a binary search. O(n log n) |
| `changes_sweep.kara` | the gaps and the reaches each sorted and swept together, a pointer into the reaches counting those below each distinct gap. O(n log n) |
| `changes_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `vec![0; (k + 2) as usize]` difference array, `std::mem::swap` to order each pair, and a running minimum; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and four
more (`k` of 0, one pair at the widest gap, two pairs wanting different
gaps, and a palindrome); 100000 values, the constraints' most, with `k`
of 100000 (random values, every value the same, and pairs whose gaps
all differ); then 3000 random arrays of 2 to 20 values with `k` of 0 to
20, folded into a checksum. `changes.py` mirrors the ★ arm, and its
output is byte-identical.

```
[2, 2, 0, 0, 1, 0]
[49994, 0, 49999]
3000 random arrays: change sum 9769, checksum 372259970
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for every target `X` from 0 to `k`, each mirrored pair
tries every pair of values from 0 to `k` whose absolute difference is
`X` and pays for the places it changes, and the answer is the cheapest
`X`. It draws 2000 random arrays of 2 to 10 values with `k` of 0 to 8,
all before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | the array reversed: the same count |
| P3 | every value `v` replaced by `k - v`: the same count |
| P4 | the pair `(0, k)` put around the array: the same count or one more |
| P5 | at most one change per pair, and none exactly when every pair has the same gap |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, change sum 2330: checksum
966011965, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same arrays gives the same sum
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the free gap left open past itself | P1 1247, P5 1020, P6 1247 |
| M2 | ★: one change reaching only from the high end | P1 20, P3 36, P6 20 |
| M3 | counts: a reach equal to X counted short | P1 412, P5 303, P6 412 |
| M4 | counts: the reach blind to k - low | P1 140, P3 243, P6 140 |
| M5 | search: a reach equal to X counted short | P1 412, P5 303, P6 412 |
| M6 | search: a gap priced as the next one up | P1 412, P5 303, P6 412 |
| M7 | sweep: a reach equal to the gap counted short | P1 412, P5 303, P6 412 |
| M8 | sweep: each gap counted as held by one pair | P1 1052, P5 307, P6 1052 |
| M9 | solution: the second change charged from the reach itself | P1 412, P5 303, P6 412 |
| M10 | solution: one change reaching only from the high end | P1 20, P3 36, P6 20 |

## Benchmarks

The bench runs the ★ arm on 10 arrays of 100000 values, the
constraints' most, with `k` of 100000 and every second value set near
its mirror so that gaps repeat, all drawn before any is answered, each
answered 15 rounds over, in all five languages. Every implementation
prints `10 arrays of 100000 values, 15 rounds: change sum 7417500,
checksum 798203137`.

BENCHTAB

## Verification

All five arms print the same output as `changes.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The four arms of my own check clean: `Vec.filled(k + 2, 0)` indexed by
`i64` gaps, `let (a, b) = (nums[i], nums[n - 1 - i])`, a `Map[i64, i64]`
walked only for a minimum, and two sorted `Vec[i64]` swept by hand.

The harness's first draft wrote its cases as `(vec![1, 0, 1, 2, 4, 3],
4)`. `karac check` warned that `vec![..]` is deprecated, the list
literal being `[a, b]`, and `karac fix` rewrote all six; the harness
takes the list literals.

LeetCode's Rust template, with the glue, took one `karac fix` run, which
reported 19 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<i32>` became `Vec[i32]`; `vec![0; (k + 2) as usize]`
became `Vec.filled(k + 2, 0)`; `let (mut x, mut y)` became `let mut (x,
y)`; `std::mem::swap(&mut x, &mut y)` became `swap(mut x, mut y)`; `let
mut s = 0` was given its type, `s: i32`; `for &v` lost its `&`; and in
the glue `&Vec<i64>` became `ref Vec[i64]`, `|&x|` lost its `&`,
`Solution::` became `Solution.` and the `as i64` on the result was
dropped. The `as usize` index casts and `n as i32` passed as written.
