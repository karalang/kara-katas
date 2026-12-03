# 3228. Maximum Number of Operations to Move Ones to the End

You are given a binary string `s`. You can perform the following
operation on the string **any** number of times: choose **any** index
`i` from the string where `i + 1 < s.length` such that `s[i] == '1'`
and `s[i + 1] == '0'`, and move the character `s[i]` to the **right**
until it reaches the end of the string or another `'1'`. Return the
**maximum** number of operations that you can perform.

```
s = "1001101"  ->  4
s = "00111"    ->  0
```

**Constraints:** `1 <= s.length <= 10^5`, `s[i]` is either `'0'` or
`'1'`.

## Approaches

Moving the leftmost movable 1 first makes every 1 stop at each block of
0s on its way to the end, so each 1 costs one operation per block of 0s
to its right, and no order does better.

| file | mechanism |
|---|---|
| `moves.kara` ★ | read left to right with the previous character kept: each block of 0s that starts just after a 1 is crossed by every 1 seen so far. O(n) |
| `moves_groups.kara` | read right to left: the blocks of 0s passed so far are counted, a block at its leftmost 0, and each 1 adds that count. O(n) |
| `moves_runs.kara` | the string cut into runs of a digit and a length in a `Vec[(char, i64)]`; every run of 0s adds the 1s before it. O(n) |
| `moves_windows.kara` | the 1s before each place in a prefix table, and each adjacent byte pair `10` adds the 1s up to its 1, through `filter`, `map` and `sum`. O(n) |
| `moves_solution.kara` | a Rust solution as LeetCode's Rust users write it: `s.as_bytes()` indexed with a running count `cnt` added at each `b'0'` after a `b'1'`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and four
more (a lone 0, a lone 1, the 1s already at the end, and three 1s
crossing three, two and one blocks of 0s); 100000 digits, the
constraints' most (`10` repeated, the 1s all first, and digits a 1 one
time in 3); then 3000 random strings of 1 to 40 digits, a 1 one time in
1 to 6, folded into a checksum. `moves.py` mirrors the ★ arm, and its
output is byte-identical.

```
[4, 0, 0, 0, 0, 6]
[1250025000, 50000, 364450853]
3000 random strings: operation sum 44683, checksum 207217839
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: from each string every operation is tried, a 1 with a 0
just after it moved right until it meets the end or another 1, and the
answer is the longest run of operations from the start. Each string's
best is remembered in a `Map`, looked up and never walked. It draws
2000 random strings of 1 to 9 digits, a 1 one time in 1 to 4, all
before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | a 0 put in front: the same count |
| P3 | a 1 put at the end: the same count |
| P4 | a 0 put at the end: one more for each 1 when the string ends in 1, else the same count |
| P5 | at most the 1s times the 0s, and 0 exactly when no 1 has a 0 just after it |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, operation sum 2339: checksum
142583856, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same strings, trying every order
of operations with `functools.lru_cache`, gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: every 0 crossed, not each block once | P1 589, P4 615, P6 589 |
| M2 | ★: each 1 counted twice | P1 903, P4 1058, P5 101, P6 903 |
| M3 | groups: a block counted where it follows a 0 | P1 735, P4 1673, P5 314, P6 735 |
| M4 | groups: the blocks counted left to right | P1 662, P2 1032, P3 1378, P4 1058, P5 278, P6 662 |
| M5 | runs: each run grown by two | P1 329, P4 726, P5 27, P6 329 |
| M6 | runs: a run of 1s counted as one 1 | P1 329, P4 726, P6 329 |
| M7 | windows: any pair with a 1 first or a 0 second | P1 1295, P3 1058, P4 615, P5 640, P6 1295 |
| M8 | windows: the 1 just before the block left out | P1 903, P4 1058, P5 413, P6 903 |
| M9 | solution: a block counted where it follows a 0 | P1 735, P4 1673, P5 314, P6 735 |
| M10 | solution: the count of 1s held at one | P1 490, P4 846, P6 490 |

## Benchmarks

The bench runs the ★ arm on 20 strings of 100000 digits, the
constraints' most, a 1 one time in 2 to 6, all drawn before any is
answered, each answered 40 rounds over, in all five languages. Every
implementation prints `20 strings of 100000 digits, 40 rounds:
operation sum 224844583480, checksum 516445682`.

BENCHTAB

## Verification

All five arms print the same output as `moves.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The runs arm was first written as Rust has it, `match runs.last_mut() {
Some(run) if run.0 == c => run.1 += 1, _ => runs.push((c, 1)) }`. `karac
check` refused `last_mut` (E0236) and said to write through an index
after checking the vector is not empty, which `karac fix` did: `if
runs.len() > 0 and runs[runs.len() - 1].0 == c { runs[runs.len() - 1].1
+= 1; } else { runs.push((c, 1)); }`, with the `else` block on one line,
which `karac fmt` then broke into three. The arm keeps the formatted
rewrite. The other three arms checked clean: a `char` held from the last
pass, a reversed range over a `Vec[char]`, and a prefix table summed
through `filter` and `map`.

Two `+` on `String` in the test code were refused (E0208: `+` on
`String` requires a `String` right operand, found `Str`). The harness's
`"1".repeat(50000) + "0".repeat(50000).as_str()` became `+
"0".repeat(50000)`, and the differential's `"0".to_string() +
s.as_str()` became `+ ref s`, both as `karac fix` wrote them.

LeetCode's Rust template, with the glue, took one `karac fix` run, which
reported 7 fixes; a second run found nothing left. `struct Solution {}`
was added; `s.as_bytes()` became `s.bytes()`; `&&` became `and`; and in
the glue `&String` became `ref String`, `Solution::` became `Solution.`,
the `s.clone()` passed to the `String` parameter became `s` and the `as
i64` on the result was dropped. The `b'1'` and `b'0'` literals and the
`i - 1` index passed as written.
