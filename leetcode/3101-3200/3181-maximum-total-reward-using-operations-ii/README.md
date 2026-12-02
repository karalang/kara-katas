# 3181. Maximum Total Reward Using Operations II

You are given an integer array `rewardValues` of length `n`,
representing the values of rewards. Initially, your total reward `x` is
0, and all indices are unmarked. You are allowed to perform the
following operation any number of times: choose an unmarked index `i`
from the range `[0, n - 1]`; if `rewardValues[i]` is greater than your
current total reward `x`, then add `rewardValues[i]` to `x` and mark
the index `i`. Return an integer denoting the maximum total reward you
can collect by performing the operations optimally.

```
rewardValues = [1, 1, 3, 3]     ->  4
rewardValues = [1, 6, 4, 3, 2]  ->  11
```

**Constraints:** `1 <= rewardValues.length <= 5 * 10^4`,
`1 <= rewardValues[i] <= 5 * 10^4`.

## Approaches

The problem of 3180 at 25 times the reach: the taken values rise, no
value is taken twice, and the reachable totals below twice the largest
value are the whole question, so every arm keeps them as a bitset and
takes each distinct value `v` in rising order by ORing the totals below
`v`, shifted up by `v`, back in.

| file | mechanism |
|---|---|
| `reward.kara` ★ | `u64` words, the totals below `v` copied up a word at a time from the top down, each source word split across the two words it lands in; the answer from the highest set bit with `leading_zeros`. O(n log n + n max / 64) |
| `reward_shortcut.kara` | no total can pass `2 m - 1` for the largest value `m`, reached whenever `m - 1` is reachable below `m`; with a `Set` of the values, `m - 1` as a value or as the sum of two distinct values is checked first, and only otherwise is the ★'s table built. O(n log n + n max / 64) at worst |
| `reward_copy.kara` | the totals below `v` cut out as a fresh `Vec[u64]` (the last word masked), shifted up by `v` into another, and ORed back in, as a bitset type with `shl` and `\|` would. O(n log n + n max / 64) |
| `reward_narrow.kara` | the ★'s copy in `u32` words, 32 totals to a word. O(n log n + n max / 32) |
| `reward_solution.kara` | a Rust solution as LeetCode's Rust users write it: `sort_unstable` and `dedup`, a `vec![0u64; n]` table, `(q, r) = (x / 64, x % 64)` with the top word masked and empty words skipped; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (`[5]`; `[7, 7, 7, 7]`, equal values, only one of which can be
taken; powers of two from 1 to 128, all of which can); three arrays of
50000 values, the constraints' longest, of 1 to 50000, of 2000 even
values of 2 to 50000 (the rest 2), which no pair can sum to the odd
`m - 1`, so the shortcut arm builds its table, and of 1 to 100; then
3000 random arrays of 1 to 12 values of 1 to 200, folded into a
checksum. `reward.py` mirrors the ★ arm, masking each shifted word back
to 64 bits, and its output is byte-identical.

```
[4, 11, 5, 7, 255]
[99997, 99986, 199]
3000 random arrays: reward sum 917829, checksum 986550830
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every order of operations is searched depth first, each
step marking any unmarked index whose value is greater than the total
so far, and the best total met anywhere wins. It draws 2000 random
arrays of 1 to 8 values of 1 to 200, all before any arm answers, so
totals reach past several words.

| | property |
|---|---|
| P1 | the total is the literal reading's |
| P2 | the array reversed: the same total |
| P3 | every value written twice: the same total |
| P4 | every value doubled: twice the total |
| P5 | at least the largest value, and below twice it |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, reward sum 548310: checksum
999090428, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same arrays, the same depth-first
search, gives the same sum and checksum. On a failure it prints the
first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M1 first copied the words from the bottom up,
which is equivalent: every new total is at least v, so it lands only in
the word holding v or above, which the copy masks or never reads, and no
word is read after it has changed; it was swapped for the top word below
v never masked.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the top word below v never masked | P1 901, P4 482, P5 867, P6 901 |
| M2 | ★: the best total read one too high | P1 2000, P4 2000, P5 138, P6 2000 |
| M3 | shortcut: m - 2 taken as the value that reaches m - 1 | P1 37, P4 73, P6 37 |
| M4 | shortcut: one value used twice in the pair | P1 16, P4 16, P6 16 |
| M5 | copy: the last low word never masked | P1 901, P4 482, P5 867, P6 901 |
| M6 | copy: no carry into the next word | P1 1182, P4 742, P6 1182 |
| M7 | narrow: the top total below v masked off | P1 188, P4 188, P5 2, P6 188 |
| M8 | narrow: the carry one bit too low | P1 1229, P4 1279, P5 66, P6 1229 |
| M9 | solution: only empty words copied | P1 2000, P5 2000, P6 2000 |
| M10 | solution: the low part not shifted | P1 1984, P4 1359, P5 493, P6 1984 |

## Benchmarks

The bench runs the ★ arm on 2 arrays of 50000 values of 1 to 50000, the
constraints' largest, both drawn before either is answered, in all five
languages. Every implementation prints `2 arrays of 50000 values: reward
sum 199996, checksum 3199906`.

BENCHTAB

## Verification

All five arms print the same output as `reward.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The ★, shortcut and copy arms first wrote `bits[w].leading_zeros() as
i64`, as Rust needs for its `u32` count; Kāra's `leading_zeros` already
returns an `i64`, `karac check` warned of a redundant cast, and `karac
fix` dropped it. Every other arm and the differential checked clean as
written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 17 fixes; a second run found nothing left. `struct
Solution {}` was added; the parameter `reward_values: Vec<i32>`, moved
into `a`, became `own Vec[i32]`; `sort_unstable()` became `sort()`; the
`as usize` casts became `as i64`, and the one on `leading_zeros()` was
dropped; `vec![0u64; n]` became `Vec.filled(n, 0u64)`; `for &x` lost
its `&`; and in the glue `Vec<..>` became `Vec[..]`, `|&x|` lost its
`&`, `Solution::` became `Solution.` and the `as i64` on the result was
dropped. The `*a.last().unwrap()`, the compound `&=` and `|=`, and the
`as i32` casts were kept as written.
