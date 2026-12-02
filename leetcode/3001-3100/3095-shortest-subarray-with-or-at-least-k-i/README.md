# 3095. Shortest Subarray With OR at Least K I

You are given an array `nums` of **non-negative** integers and an
integer `k`.

An array is called **special** if the bitwise `OR` of all of its
elements is **at least** `k`.

Return *the length of the **shortest special non-empty subarray** of*
`nums`, *or return* `-1` *if no special subarray exists*.

```
nums = [1,2,3], k = 2   ->  1
nums = [2,1,8], k = 10  ->  3
nums = [1,2],   k = 0   ->  1
```

**Constraints:** `1 <= nums.length <= 50`; `0 <= nums[i] <= 50`; `0 <=
k < 64`.

## Approaches

Growing a subarray can only set more bits, so its OR never falls: the
shortest special subarray ending at each place starts at the latest
start that still reaches k, and that start never moves back. An OR
cannot be undone value by value, so a window keeps, for each bit, how
many of its values hold it.

| file | mechanism |
|---|---|
| `window.kara` ★ | a sliding window with a count per bit in `[0; 30]`, its OR rebuilt from the counts; it grows on the right and gives up values on the left while its OR still reaches k. O(30 n) |
| `window_brute.kara` | from every start, the OR grown a value at a time until it reaches k. O(n^2) |
| `window_ends.kara` | the subarrays ending at each place have at most 31 distinct ORs, kept with the latest start that gives each; moving right, each is ORed with the new value and equal ones merged. O(31 n) |
| `window_search.kara` | a binary search over the length, each length checked by sliding a fixed window of bit counts across the array. O(30 n log n) |
| `window_solution.kara` | a Rust solution as LeetCode's Rust users write it: two index loops, each start's OR grown with `\|=` until it reaches k, the best kept in an `Option<usize>` and returned by `map_or(-1, ..)`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 100000
values each holding each of six bits with chance 1/8, for k = 63 and k
= 40; then 20000 random arrays of 1 to 50 values up to 50, each with k
up to 63, the lengths summed and a checksum. `window.py` mirrors the ★
arm, and its output is byte-identical.

```
1 3 1
2 1
20000 random arrays: length sum 23513, checksum 634459399
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subarray `nums[i..=j]` taken, its OR folded from
scratch, and the shortest whose OR reaches k kept, -1 when none does.
It draws 2000 random arrays of 1 to 12 values up to 50, each with k up
to 63, all before any arm answers.

| | property |
|---|---|
| P1 | the length is the literal reading's |
| P2 | the array reversed: the same length |
| P3 | k = 0: 1 |
| P4 | k appended to the array: 1 |
| P5 | every value and k doubled: the same length |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, length sum 2095: checksum
308643032, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same arrays, `reduce` over
every slice, gives the same sum and checksum. On a failure it prints the
first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: an OR equal to k not enough | P1 68, P3 3, P4 720, P6 68 |
| M2 | ★: a value leaving the window keeping its bits counted | P1 451, P6 451 |
| M3 | brute: an OR equal to k not enough | P1 68, P3 3, P4 720, P6 68 |
| M4 | brute: each start's own value left out | P1 1766, P2 237, P3 2000, P4 2000, P6 1766 |
| M5 | ends: only ORs equal to the last kept | P1 451, P6 451 |
| M6 | ends: the new value alone taken as OR 0 | P1 1733, P2 237, P4 1967, P6 1733 |
| M7 | search: each window one value too long | P1 349, P2 159, P6 349 |
| M8 | search: no window at all answered 0 | P1 234, P6 234 |
| M9 | solution: the OR replaced by the latest value | P1 451, P6 451 |
| M10 | solution: no subarray answered 0 | P1 234, P6 234 |

## Benchmarks

The statement stops at 50 values; the bench runs the ★ arm far past
that. It builds 2 arrays of 200000 values, each holding each of 20 bits
with chance 1/16, all first, then answers each with k just under 2^20,
in all five languages, every answer folded into the checksum. Every
implementation prints `2 arrays of 200000 values: checksum 439`.

BENCHTAB

## Verification

All five arms print the same output as `window.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

Three arms first named their running OR `or`, which is a keyword in
Kāra (`a or b`); `karac check` refused it with E_RESERVED_KEYWORD, and
`karac fix` wrote the raw identifier `r#or` at every use (3 in the
brute arm, 4 in the ends arm, 2 in the search arm). The ★ arm checked
clean as written. The harness's second long query first asked for k =
64, which no value below 64 can reach: the brute arm then walks every
start to the end, 5 * 10^9 steps, so the harness asks for k = 40
instead, and the arrays with no answer come from the random cases.

LeetCode's Rust template took 14 `karac fix` edits in one run, the glue
included: `struct Solution {}` was added; `Vec<i32>` became `Vec[i32]`
and `Option<usize>` became `Option[i64]`; in the glue `&Vec<i64>`
became `ref Vec[i64]`, the closure's `|&x|` became `|x|`, `Solution::`
became `Solution.` and the `as i64` on the `i32` answer was dropped.
