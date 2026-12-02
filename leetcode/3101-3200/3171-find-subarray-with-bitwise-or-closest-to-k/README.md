# 3171. Find Subarray With Bitwise OR Closest to K

You are given an array `nums` and an integer `k`. Find a subarray of
`nums` such that the absolute difference between `k` and the bitwise
OR of the subarray elements is as small as possible, that is, choose
`l` and `r` minimizing `|k - (nums[l] OR nums[l + 1] ... OR
nums[r])|`. Return the minimum possible value of the absolute
difference.

```
nums = [1, 2, 4, 5], k = 3   ->  0
nums = [1, 3, 1, 3], k = 2   ->  1
nums = [1],          k = 10  ->  9
```

**Constraints:** `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^9`,
`1 <= k <= 10^9`.

## Approaches

The OR of a subarray only gains bits as it widens, so the subarrays
ending at an index have at most 31 distinct ORs, and for a fixed end
the OR is monotone in the start. Each arm uses one of these.

| file | mechanism |
|---|---|
| `closest.kara` ★ | the distinct ORs ending at each index rebuilt from the ones before, each the last ORed with the new value, kept distinct by comparing with the newest, and each compared with `k`. O(n log max) |
| `closest_window.kara` | a window shrunk from the left while its OR is above `k`, the OR kept as a count per bit in an `Array[i64, 31]` so a value can leave, and read back through a closure. O(30 n) |
| `closest_sparse.kara` | a sparse table of ORs over power-of-two spans, so any range's OR is two lookups through a closure; for each left end a binary search finds the last OR at most `k`, and it and the next are the candidates. O(n log n) |
| `closest_inplace.kara` | a copy of the array in which slot `j` holds the OR of `nums[j..=i]`, the new value ORed leftwards until a slot already has its bits. O(n log max) |
| `closest_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `HashSet<i32>` of the ORs ending at the previous index, a new set built from it each step, and every member compared with `k`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and two
more (`k` equal to the OR of everything; `k = 1` against ten 10^9s); then
three arrays of 10^5 values, the constraints' most (values up to 10^9
with `k` up to 10^9; values of one bit of the lowest 30 each with `k =
123456789`; values up to 1000 with `k = 777`); then 3000 random arrays
of 1 to 12 values of 1 to 64 with `k` of 1 to 100, folded into a
checksum. `closest.py` mirrors the ★ arm, and its output is
byte-identical.

```
[0, 1, 9, 0, 999999999]
[3930, 2500, 0]
3000 random arrays: gaps sum 35491, checksum 606940875
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subarray `nums[l..=r]` is taken, its OR worked
out from scratch, and the least `|k - OR|` over all of them is the
answer. It draws 2000 random arrays of 1 to 10 values of 1 to 64 with
`k` of 1 to 100, all before any arm answers.

| | property |
|---|---|
| P1 | the gap is the literal reading's |
| P2 | the array reversed: the same gap |
| P3 | every value and `k` shifted left 3 bits: eight times the gap |
| P4 | every value written twice in a row: the same gap |
| P5 | `k` made the OR of one of the subarrays: a gap of 0 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, gaps sum 25400: checksum
557742279, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same arrays, the same ORs from
scratch, gives the same sum and checksum. On a failure it prints the
first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M5 and M6 replace an edit that let the gap stay
at i64.MAX, which overflowed the differential's eightfold check and
stopped it, and an edit to the span lengths that turned out to cover
every range anyway.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: an earlier OR carried without the new value | P1 785, P5 1113, P6 785 |
| M2 | ★: the ORs never carried to the next index | P1 785, P5 1113, P6 785 |
| M3 | window: the right value's bits taken off as the left leaves | P1 811, P2 942, P5 557, P6 811 |
| M4 | window: bit 0 left out of the OR | P1 1342, P3 1342, P5 1519, P6 1342 |
| M5 | sparse: the search stepping two past a midpoint that fits | P1 1042, P2 886, P4 1360, P5 939, P6 1042 |
| M6 | sparse: each doubled span built from overlapping halves | P1 243, P2 248, P4 208, P5 268, P6 243 |
| M7 | inplace: the new value carried back one slot only | P1 223, P5 240, P6 223 |
| M8 | inplace: a slot overwritten by the new value | P1 785, P5 1113, P6 785 |
| M9 | solution: an earlier OR carried without the new value | P1 785, P5 1113, P6 785 |
| M10 | solution: a signed difference taken | P1 1704, P5 1705, P6 1704 |

## Benchmarks

The bench runs the ★ arm on 16 arrays of 100000 values, the
constraints' most, by turns values up to 10^9 and values of one bit of
the lowest 30 (whose ORs ending at an index run to 30 distinct), each
with `k` up to 10^9, all drawn before any is answered, in all five
languages. Every implementation prints `16 arrays of 100000 values:
gaps sum 33410, checksum 446235527`.

BENCHTAB

## Verification

All five arms print the same output as `closest.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The sparse arm first wrote `let (mut a, mut b) = (lo, n - 1);`, `mut`
inside the pattern (E0001), and one `karac fix` run made it `let mut
(a, b) = ..`. The differential's literal reading first named its
running OR `or`, which is a keyword in Kāra (E_RESERVED_KEYWORD); it was
renamed by hand. Its doubling of each value first wrote
`flat_map(|v| [v, v])`, which Rust accepts for any `IntoIterator`;
Kāra's `flat_map` takes a closure returning an `Iterator` (E0200), and
`karac fix` added `.into_iter()`. The ★, window and in-place arms
checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 23 fixes; a second run found nothing left. The `use
std::collections::HashSet;` line became `struct Solution {}`; each
`HashSet<i32>` became `Set[i32]` with `HashSet::new()` as `Set.new()`;
`Vec<i32>` became `Vec[i32]`; `i32::MAX` became `i32.MAX`; the patterns
`&x` and `&y` in the three loops lost their `&`; and in the glue `|&x|`
lost its `&`, `Solution::` became `Solution.`, and the `as i64` on the
result was dropped. The `as i32` casts in the glue were kept as
written.
