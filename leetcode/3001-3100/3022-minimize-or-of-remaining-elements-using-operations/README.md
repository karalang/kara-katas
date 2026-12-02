# 3022. Minimize OR of Remaining Elements Using Operations

You are given a **0-indexed** integer array `nums` and an integer `k`.

In one operation, you can pick any index `i` of `nums` such that `0 <=
i < nums.length - 1` and replace `nums[i]` and `nums[i + 1]` with a
single occurrence of `nums[i] & nums[i + 1]`, where `&` represents the
bitwise `AND` operator.

Return *the **minimum** possible value of the bitwise* `OR` *of the
remaining elements of* `nums` *after applying **at most*** `k`
*operations*.

```
nums = [3, 5, 3, 2, 7],              k = 2  ->  3
nums = [7, 3, 15, 14, 2, 8],         k = 4  ->  2
nums = [10, 7, 10, 3, 9, 14, 9, 4],  k = 1  ->  15
```

**Constraints:** `1 <= nums.length <= 10^5`; `0 <= nums[i] < 2^30`;
`0 <= k < nums.length`.

## Approaches

| file | mechanism |
|---|---|
| `least.kara` ★ | bit by bit from the top, try to keep the bit out of the answer along with every bit already kept out. A run of neighbours merges into a value free of those bits when its AND is; walking left to right, a run closes as soon as its AND clears them, and each value that closes none costs a merge. More than k merges and the bit stays in. O(30 n) |
| `least_cuts.kara` | the same search, the check counting cuts: n values cut into c runs take n - c merges, and a run still open at the end merges into the one before, so at least one cut must fall. The answer is the complement of the bits kept out. O(30 n) |
| `least_scan.kara` | the check as an iterator: `scan` carries the running AND and yields whether each value closed a run, counted with `filter`; the bits folded from the top with `fold` over a tuple. O(30 n) |
| `least_ands.kara` | the check as a dynamic programme, not a greedy walk: after each value, every distinct AND of a run ending there, at most 31, each with the fewest merges to reach it, and the fewest merges to cut the whole array. O(30 * 31 n) |
| `least_solution.kara` | a Rust solution as LeetCode's Rust users write it: `mask` grown by each bit from the top, `cur` starting at -1, and a bit that needs more than k merges put back with `mask ^= 1 << b`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 10^5
values below 2^30, LeetCode's most, with half as many operations, none,
and all but one; then the answers' sum and a checksum over 2000 random
arrays of 1 to 30 values below 4, 16 or 2^30. `least.py` mirrors the ★
arm and its output is byte-identical.

```
3 2 15
805306367 1073741823 0
2000 random arrays: OR sum 396258890647, checksum 429994173
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way to do at most k operations, each replacing a
neighbouring pair by its AND, searched from the array itself, and the
least OR of any array reached, with a `Map[(Vec[i64], i64), i64]` memo
on the array and the operations left. It draws 2000 random arrays of 1
to 7 values below 4, 16 or 64, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | `nums` reversed: the same answer |
| P3 | every value shifted left by 3: the answer shifted by 3 |
| P4 | one operation more, when there is room: no larger |
| P5 | the answer is a submask of the OR of all and holds the AND of all |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, OR sum 28203: checksum 513601290,
60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same arrays gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a bit kept out when the merges come to k + 1 | P1 1285, P5 410, P6 1285 |
| M2 | ★: the run not started afresh after it clears | P1 986, P2 790, P6 986 |
| M3 | cuts: a run left open at the end counted as cut | P1 1285, P5 410, P6 1285 |
| M4 | cuts: the run never started afresh | P1 986, P2 790, P6 986 |
| M5 | scan: a close carrying the cleared AND on | P1 986, P2 790, P6 986 |
| M6 | scan: the merges taken as the closes | P1 2000, P3 2000, P5 2000, P6 2000 |
| M7 | ands: a new run starting with nothing spent | P1 659, P2 416, P6 659 |
| M8 | ands: a run kept as the first of its AND, not the cheapest | P1 1257, P3 1257, P5 1257, P6 1257 |
| M9 | solution: each merge counted twice | P1 989, P6 989 |
| M10 | solution: a bit that cannot be cleared left in the mask | P1 753, P3 1545, P5 394, P6 753 |

## Benchmarks

The bench draws 20 arrays of 10^5 values below 2^30, LeetCode's most,
each with a random k, all first, then answers each 5 times by the ★
arm in all five languages, every answer folded into the checksum.
Every implementation prints `20 arrays of 100000 values, 5 rounds:
checksum 272472412`.

BENCHTAB

## Verification

All five arms print the same output as `least.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`. The interpreter takes about 107 seconds on `least_ands.kara`,
the 31-wide programme over 10^5 values three times, against 2 for the ★.

## Writing it

Three arms of my own checked clean as written: `run & x & trial` with
`run` starting at -1, `((1 << 30) - 1) & ~out`, a `scan` closure that
returns `Some((state, item))` as Kāra's `scan` takes it, and a `fold`
over `(0..30).rev()` with a tuple state destructured in the closure's
parameter. The programme arm wrote Rust's `match next.last_mut() {
Some(last) if last.0 == a => last.1 = .., _ => next.push(..) }`; the
check refused `last_mut` (E0236), as a `Vec` is written through an
index, and `karac fix` rewrote the `match` to `if next.len() > 0 and
next[next.len() - 1].0 == a { next[next.len() - 1].1 = .. } else {
next.push(..); }`.

LeetCode's Rust template took 13 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; `for &x in &nums` became `for x in ref nums`; the
`&Vec<i64>` parameter became `ref Vec[i64]`, the `|&x|` lost its `&`,
`Solution::` took `.`, and the final `as i64` went. `let mut cur = -1`
and `mask ^= 1 << b` passed as written.
