# 1871. Jump Game VII

You are given a 0-indexed binary string `s` and two integers `minJump`
and `maxJump`. In the beginning, you are standing at index `0`, which is
equal to `'0'`. You can move from index `i` to index `j` if `i + minJump
<= j <= min(i + maxJump, s.length - 1)` and `s[j] == '0'`. Return `true`
if you can reach index `s.length - 1` in `s`, or `false` otherwise.

```
s = "011010",   minJump = 2, maxJump = 3    ->  true
s = "01101110", minJump = 2, maxJump = 3    ->  false
```

**Constraints:** `2 <= s.length <= 10^5`, `s[i]` is either `'0'` or
`'1'`, `s[0] == '0'`, `1 <= minJump <= maxJump < s.length`.

The arms are `fn can_reach(s: String, min_jump: i64, max_jump: i64) ->
bool`.

## Approaches

| file | mechanism |
|---|---|
| `can_reach.kara` ★ | one pass, each place reachable when it is a zero and some reachable place lies in the window of starts that can jump to it, the window's count moved one place at a time. O(n) |
| `can_reach_prefix.kara` | prefix counts of the reachable places, so each place asks its window of starts in O(1). O(n) |
| `can_reach_farthest.kara` | a search over the places reached, in order, each scanning only the landings past the farthest any earlier place scanned. O(n) |
| `can_reach_ranges.kara` | each reachable place opens its range of landings in a difference array, and the running sum says whether any range is open. O(n) |
| `can_reach_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ arm over `s.as_bytes()` and `usize` jumps), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`true
false`); five edges, the shortest string open and closed, one jump from
the start to the end over a wall of three, a wall of five against jumps
of 2 to 4, and a zero the only jump passes over (`true false true false
true`); the constraints' most, 10^5 zeros by steps of 1, a wall of
99,998 ones crossed in one jump, and a zero at every third place with
jumps of 2 (`the most: true true false`); and 3000 random cases of 2 to
20 places, each place after the first a zero with a chance drawn per
case, and jumps drawn inside the string (`3000 random cases: 953 reach
the end, checksum 929161167`). `can_reach.py` mirrors the ★ arm, and its
output is byte-identical; a Python search that tries every jump from
every place reached agrees with it on the edges and on 3000 more random
cases. Every arm gives the same output under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The Rust solution takes 9 fixes by `karac fix`'s count, and its diff is:
`struct Solution {}` added; `s.as_bytes()` to `s.bytes()`; `min_jump as
usize, max_jump as usize` to `min_jump as i64, max_jump as i64`, as Kāra
indexes with `i64`; `vec![false; n]` to `Vec.filled(n, false)`; `&&` to
`and` three times; and in the harness, `Solution::` to `Solution.`. The
solution takes `i32` jumps, so its harness narrows them. Every arm's
output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every place reached so far tries every jump it may take onto
a zero inside the string, round after round, until no new place is
reached. It runs 2000 random cases drawn as the harness draws them. Each
arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | with a zero at both ends, the string reversed gives the same answer, every path walked backwards |
| P3 | a longest jump one longer, or the first one turned into a zero, never takes a reachable end away |
| P4 | no end is reached when it is a one |
| P5 | after `maxJump - 1` more ones and a zero, the new end is reached exactly when the old one was, by one longest jump from it; after `maxJump` ones and a zero, never |
| P6 | the ★ arm's answer |

As first written it was refused once: the string with one place opened
was built as `s[..k].to_string() + "0" + s[k + 1..]`, and `+` on a
`String` takes an owned `String`, not the `Str` view the last slice
gives. Check offered `.to_string()` on it, which `karac fix` wrote, its
1 fix. All 60,000 checks pass on every arm: `2000 cases: checksum
762662318, 60000 checks over 5 arms: 0 failures`, under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.
Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the window of starts closed one place early, so the longest jump is lost | P1 360, P5 2000, P6 1440 |
| M2 | ★: a one taken as a place to land | P1 785, P4 709, P5 1197, P6 3140 |
| M3 | prefix: the window of starts begun one place late, so the longest jump is lost | P1 377, P5 252, P6 377 |
| M4 | prefix: the window of starts ended one place early, so the shortest jump is lost | P1 280, P6 280 |
| M5 | farthest: the last landing of each range skipped | P1 629, P6 629 |
| M6 | farthest: the scan from the start begun past its shortest jump | P1 240, P2 20, P6 240 |
| M7 | ranges: each range closed one place early | P1 377, P5 252, P6 377 |
| M8 | ranges: a range that starts at the last place never opened | P1 238, P2 20, P5 32, P6 238 |
| M9 | solution: a jump of exactly `min_jump` from the start not counted | P1 629, P6 629 |
| M10 | solution: a one, or any place with no start, taken as reached | P1 1245, P4 885, P5 2000, P6 1245 |

## Benchmarks

The bench builds 200 strings of 10^4 places once, each place after the
first a zero with a chance from one half to nine tenths drawn per
string, and makes 10^4 calls of the ★ arm, each call's string and jumps
drawn from the checksum so far, `minJump` from 1 to 5 and `maxJump` up
to 9 past it. Each call is handed the string itself, not a copy. It
checks clean as first written. Every implementation prints `10000 calls:
checksum 976051174`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.57 s against Rust's 0.17 s (0.48 s with overflow checks
on), C's 0.14 s and Go's 0.53 s; Python takes 14.5 s.
