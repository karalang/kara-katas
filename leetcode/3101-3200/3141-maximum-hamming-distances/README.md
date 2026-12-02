# 3141. Maximum Hamming Distances

You are given an array `nums` and an integer `m`, with each element
`nums[i]` satisfying `0 <= nums[i] < 2^m`. Return an array `answer` of
the same length as `nums`, where `answer[i]` is the maximum Hamming
distance between `nums[i]` and any other element `nums[j]` in the
array. The Hamming distance between two binary integers is the number
of bit positions where the bits differ (with leading zeroes added to
the shorter one if needed).

```
nums = [9, 12, 9, 11], m = 4  ->  [2, 3, 2, 3]
nums = [3, 4, 6, 10],  m = 4  ->  [3, 3, 2, 3]
```

**Constraints:** `1 <= m <= 17`, `2 <= nums.length <= 2^m`,
`0 <= nums[i] < 2^m`.

## Approaches

The value farthest from `x` differs from it in the most bits, so it is
the one nearest to `x`'s complement `~x`: the answer is `m` less the
fewest bit flips from `x` to the complement of some value. Those fewest
flips, for every mask at once, are a breadth-first search over the
hypercube of all `2^m` masks started from every complement together.
A value's own complement is in the search too, but it lies `m` flips
away and so only ever offers the answer 0, which any other element
matches or beats.

| file | mechanism |
|---|---|
| `hamming.kara` ★ | one breadth-first search over all `2^m` masks from every complement at once, a `Vec` queue read by a head index; the answer is `m - flips[x]`. O(m 2^m) |
| `hamming_sweep.kara` | the flips start at 0 on the complements and `m + 1` elsewhere, and one sweep per bit lets every mask take its neighbour across that bit plus one; after the sweep for bit `k` every way of flipping bits `0..=k` has been seen, so `m` sweeps settle every mask. O(m 2^m) |
| `hamming_pairs.kara` | the values put in a `SortedSet` first, so a repeated value is compared once, and each value's answer the most set bits (`count_ones`) in its XOR with any of them. O(n d) |
| `hamming_levels.kara` | the search a whole distance at a time: each level a `Vec` of the masks first reached at that distance, a `Set` of every mask seen, and a `Map` of the flips. O(m 2^m) |
| `hamming_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `VecDeque` breadth-first search from every complement over a `vec![-1; 1 << m]` table, `i32` and `usize` throughout; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 2000 values
of 17 bits, the constraints' widest, as one array, its answers summed
and folded into a checksum; then 2000 random arrays of 2 to 12 values
(at most `2^m`) of `m` = 1 to 6 bits, folded into a checksum.
`hamming.py` mirrors the ★ arm, and its output is byte-identical.

```
[2, 3, 2, 3] [3, 3, 2, 3]
17 bits: answer sum 30308, checksum 957805287
2000 random arrays: checksum 833611022
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each value, every other value of the array is
compared bit by bit over the `m` bits and the most differing bits kept.
It draws 2000 random arrays of 2 to 12 values (at most `2^m`) of `m` =
1 to 6 bits, and a mask below `2^m` for each, all before any arm
answers.

| | property |
|---|---|
| P1 | the answers are the literal reading's |
| P2 | the array reversed: the answers reversed |
| P3 | every value XORed with one mask: the same answers |
| P4 | the array written twice, with one more bit: its answers twice |
| P5 | one more bit, zero in every value: the same answers |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, answer sum 33368: checksum
743097180, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same arrays, the largest
`bin(x ^ y).count('1')` over the other values, gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the search started from the values, not their complements | P1 1737, P2 1737, P4 2000, P5 2000, P6 1737 |
| M2 | ★: bit 0 never flipped | P1 771, P2 771, P4 771, P5 385, P6 771 |
| M3 | sweep: the values themselves seeded, not their complements | P1 1737, P2 1737, P4 2000, P5 2000, P6 1737 |
| M4 | sweep: a neighbour taken without the flip that reaches it | P1 1737, P2 1737, P4 2000, P5 2000, P6 1737 |
| M5 | pairs: the fewest differing bits kept, not the most | P1 1793, P2 1793, P4 1793, P6 1793 |
| M6 | pairs: the shared bits counted, not the differing | P1 1882, P2 1882, P3 1626, P4 1882, P6 1882 |
| M7 | levels: the first level counted at distance 1 | P1 2000, P2 2000, P4 2000, P6 2000 |
| M8 | levels: the flips returned, not m less them | P1 1856, P2 1856, P4 1761, P5 2000, P6 1856 |
| M9 | solution: bit 0 left out of the complement | P1 1710, P2 1710, P4 1710, P6 1710 |
| M10 | solution: every step counted as no flip | P1 1737, P2 1737, P4 2000, P5 2000, P6 1737 |

## Benchmarks

The bench runs the ★ arm on four arrays of 100000 values, the
constraints' longest, of 17 bits, the widest, drawn from the low `2^14`
to `2^17` masks, so the search starts from a few or from most of the
`2^17` masks; all drawn before any is answered, each answered 6 rounds
over, in all five languages. Every implementation prints `4 arrays of
100000 values of 17 bits, 6 rounds: checksum 687152470`.

BENCHTAB

## Verification

All five arms print the same output as `hamming.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 17 fixes; a second run found nothing left. `use
std::collections::VecDeque;` was replaced by `struct Solution {}`
(`VecDeque` needs no import); `Vec<i32>` became `Vec[i32]`;
`vec![-1; 1 << m]` became `Vec.filled(1 << m, -1i32)`;
`VecDeque::new()` became `VecDeque.new()`; `for &x in &nums` became
`for x in ref nums`; `|&x|` became `|x|`; and in the glue `Vec<i32>`
became `Vec[i32]` and `Solution::` became `Solution.`. The `as usize`
and `as i32` casts were kept as written.
