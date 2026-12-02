# 3036. Number of Subarrays That Match a Pattern II

You are given a **0-indexed** integer array `nums` of size `n`, and a
**0-indexed** integer array `pattern` of size `m` consisting of
integers `-1`, `0`, and `1`.

A subarray `nums[i..j]` of size `m + 1` is said to match the `pattern`
if the following conditions hold for each element `pattern[k]`:

- `nums[i + k + 1] > nums[i + k]` if `pattern[k] == 1`.
- `nums[i + k + 1] == nums[i + k]` if `pattern[k] == 0`.
- `nums[i + k + 1] < nums[i + k]` if `pattern[k] == -1`.

Return *the **count** of subarrays in* `nums` *that match the*
`pattern`.

```
nums = [1, 2, 3, 4, 5, 6],        pattern = [1, 1]      ->  4
nums = [1, 4, 4, 1, 3, 5, 5, 3],  pattern = [1, 0, -1]  ->  2
```

**Constraints:** `2 <= n <= 10^6`; `1 <= nums[i] <= 10^9`;
`1 <= m < n`; `-1 <= pattern[i] <= 1`.

## Approaches

| file | mechanism |
|---|---|
| `matching.kara` ★ | Knuth-Morris-Pratt over the signs of the steps: the pattern's failure table built once, then the steps read left to right, the matched length falling back through the table on a mismatch and a match counted each time it reaches m. O(n + m) |
| `matching_z.kara` | the Z-function over the pattern, a separator 2 no sign can equal, then the signs, `extend`ed from `windows(2)`; the matches are the Z values past the separator equal to m. O(n + m) |
| `matching_hash.kara` | Rabin-Karp: each sign a digit 0, 1 or 2 in base 3, the pattern hashed once and each window of m signs rolled along, under two primes at once, a window counted when both hashes equal the pattern's. O(n + m) |
| `matching_find.kara` | as text: the signs written as a `String` of `a`, `b` and `c`, the pattern the same way, and the matches counted by `find` from one past each match found, so overlapping matches all count. O(n m) |
| `matching_solution.kara` | a Rust solution as LeetCode's Rust users write it: the pattern, a 2, then `(w[1] - w[0]).signum()` over `nums.windows(2)` pushed into one `Vec<i32>`, and its prefix function in a `vec![0usize; ..]`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 1000000
heights, LeetCode's most, all equal with the pattern `[0]`, zigzagging
with `[1, -1]`, and climbing three and falling three with
`[1, 1, -1, -1]`; then the matches and a checksum over 3000 random
cases of 2 to 1000 heights up to 2, 3 or 10^9, each with a pattern of
1 to 2, 4 or 8 steps. `matching.py` mirrors the ★ arm and its output
is byte-identical.

```
4 2
999999 499999 166666
3000 random cases: 204142 matches, checksum 680696157
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subarray of m + 1 heights cut out as a slice of
its own, and counted when every k has `pattern[k] == 1` with the next
height greater, or 0 with it equal, or -1 with it less. It draws 2000
random cases of 2 to 12 heights up to 2, 3 or 50, each with a pattern
of 1 to 4 steps, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the heights and the pattern reversed, the pattern's signs flipped: the same answer |
| P3 | every height h made 1000000001 - h, the pattern's signs flipped: the same answer |
| P4 | every height doubled plus 5: the same answer |
| P5 | 0 <= the answer <= n - m, and with the last height and the last step dropped the answer is no smaller |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, 1510 matches: checksum 583303111,
60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same cases gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a mismatch while reading starting over | P1 26, P2 10, P6 26 |
| M2 | ★: the last step never read | P1 302, P2 347, P6 302 |
| M3 | z: the separator 0, a value a step can take | P1 254, P2 213, P5 19, P6 254 |
| M4 | z: a match one step short counted | P1 1193, P2 570, P5 15, P6 1193 |
| M5 | hash: the leaving sign weighted one power too high | P1 556, P2 377, P3 195, P6 556 |
| M6 | hash: the first window never counted | P1 329, P2 347, P6 329 |
| M7 | find: the search going on past the whole match | P1 23, P6 23 |
| M8 | find: up written as down | P1 844, P6 844 |
| M9 | solution: a mismatch starting the prefix over | P1 26, P2 10, P6 26 |
| M10 | solution: a match at the last step not counted | P1 302, P2 347, P6 302 |

## Benchmarks

The bench draws 10 cases of 1000000 heights from 1 to 3, LeetCode's
longest, each with a pattern of 3 to 10 steps, all first, then answers
each 10 times by the ★ arm in all five languages, every answer folded
into the checksum. Every implementation prints `10 cases of 1000000
heights, 10 rounds: checksum 118779926`.

BENCHTAB

## Verification

All five arms print the same output as `matching.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`. The interpreter takes 258 seconds on `matching_find.kara`
against 0.6 under `karac __mir-llvm-run`: on `__mir-run` every string
method copies its whole receiver first, so `text[from..]` costs the
whole text even for a short piece, and the find loop's cuts add up to
the square of the 10^6 signs. Measured alone, `text[from..from + 1]`
over every `from` of a text of 300000 letters takes 2.75 seconds there
and of 600000 letters 10.8. Filed as kara `B-2026-12-02-263` (perf).

## Writing it

Three arms of my own checked clean as written: the KMP loops,
`s.extend(nums.windows(2).into_iter().map(..))` with
`z[m + 1..].iter().filter(..).count()`, and the hash arm's two
`[i64; 2]` states compared whole with `have == want`. The text arm
first picked its letter with `|d: i64| ["a", "b", "c"][d + 1]`; the
check refused the move out of the array, whose literals are `String`s
(E0515), and `karac fix` added `.clone()`. It then built the pattern's
text with `.map(|p| letter(p)).collect()` into a `String`; the check
refused it (E0200: `String` collects `char`s, not `String`s), and
`karac fix` rewrote it to
`Vec[String].from_iter(..).join("")`. `text[from..].find(..)` in a
`while let` passed as written.

LeetCode's Rust template took 24 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; `vec![0usize; s.len()]` became
`Vec.filled(s.len(), 0)`; `&&` became `and`; the `&Vec<i64>`
parameters became `ref Vec[i64]`; `Solution::` took `.`, the `|&x|`s
lost their `&` and the final `as i64` went. `for w in nums.windows(2)`
and `(w[1] - w[0]).signum()` on `i32`s passed as written.
