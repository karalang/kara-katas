# 3361. Shift Distance Between Two Strings

You are given two strings `s` and `t` of the same length and two
arrays `nextCost` and `previousCost` of 26 integers. In one operation
you may shift `s[i]` to the next letter of the alphabet, `z` going to
`a`, at a cost of `nextCost[j]`, or to the letter before, `a` going to
`z`, at a cost of `previousCost[j]`, `j` being the letter's index.
Return the least total cost to turn `s` into `t`.

```
s = "abab", t = "baba", nextCost = [100,0,0,...], previousCost = [1,100,0,...]  ->  2
s = "leet", t = "code", nextCost = [1,1,...],     previousCost = [1,1,...]      ->  31
```

**Constraints:** `1 <= s.length == t.length <= 10^5`, `s` and `t` are
lowercase English letters, `0 <= nextCost[i], previousCost[i] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `shift.kara` ★ | prefix sums of the costs over the alphabet laid out twice, so a shift forward from `a` to `b` is the sum of `nextCost` over `a` up to `b - 1` and a shift backward the sum of `previousCost` over `b + 1` up to `a`, both read in O(1); each letter takes the cheaper way round. O(n + 26) |
| `shift_table.kara` | a `Vec[Array[i64, 26]]` table of what turning each letter into each other costs, every entry walked out both ways round the alphabet once, then each pair looked up through `chars().zip(..).map(..).sum()`. O(n + 26^2) |
| `shift_walk.kara` | each pair of letters walked out on its own, a step at a time, once forward and once backward, and the cheaper walk kept. O(26 n) |
| `shift_floyd.kara` | the alphabet as a graph of 26 letters, an edge to the next letter costing `nextCost` and to the one before `previousCost`, and every letter's cheapest way to every other by Floyd-Warshall, in a `struct` with a `build` constructor and a `dist(self, a: char, b: char)` method. O(n + 26^3) |
| `shift_solution.kara` | a Rust solution as LeetCode's Rust users write it: `as_bytes()` on both strings, the distances walked with `(j + 1) % 26` and `(j + 25) % 26` over `usize` letters, the costs widened with `as i64`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (a string to itself, `z` to `a` the short way, and `a` to `z` with
the short way dear), on one line; then 10^5 letters, the constraints'
most, with costs up to 10^9 (`a`s to `z`s, random letters, and random
letters to the same letters), on one line; then 2000 random pairs of 1
to 30 letters from the first 1 to 26, costs from 0 to a top of 0 to 20,
folded into a sum and a checksum. `shift.py` mirrors the ★ arm, and its
output is byte-identical.

```
[2, 31, 0, 1, 25]
[72069979100000, 296535913007653, 0]
2000 random pairs: sum 642900, checksum 344381539
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each place, the least that any sequence of the two
operations costs to turn `s`'s letter into `t`'s, found by relaxing
every letter's best cost, an `Option` per letter, through both
operations until nothing changes. It draws 2000 random pairs of 1 to 8
letters from the first 1 to 26, costs from 0 to a top of 0 to 10, all
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | `s` to itself: 0; `s` to `t`: no less than 0 |
| P3 | `t` to `s`, `nextCost` taken as `previousCost` moved one letter on and `previousCost` as `nextCost` moved one letter back: the same answer |
| P4 | both strings reversed, every cost doubled: twice the answer |
| P5 | every letter of both strings moved one on, the costs moved one on with them: the same answer |
| P6 | each arm agrees with at least three of the other four |

P3 holds because going back from `b` to `a` pays `previousCost` of `b`,
`b - 1`, ..., `a + 1`, the same letters' places that going forward from
`a` pays `nextCost` of, moved one on. It prints `2000 pairs, sum 92603:
checksum 137565316, 60000 checks over 5 arms: 0 failures` under every
lane in Verification. A Python reading of the same pairs, the same
relaxation, gives the same sum and checksum. On a failure it prints the
first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the way forward read one letter short | P1 182, P3 326, P5 6, P6 182 |
| M2 | ★: every letter going forward | P1 1455, P3 1681, P6 1455 |
| M3 | table: a step back paying the cost of the letter it lands on | P1 1246, P3 1513, P6 1246 |
| M4 | table: the dearer way kept | P1 1698, P6 1698 |
| M5 | walk: a step paying the cost of the letter it lands on | P1 1516, P3 1556, P6 1516 |
| M6 | walk: the walk back taken forward | P1 1580, P3 1681, P6 1580 |
| M7 | floyd: the edge back from a letter costing its nextCost | P1 1351, P3 1603, P6 1351 |
| M8 | floyd: only paths through letters before the last | P1 350, P5 29, P6 350 |
| M9 | solution: the walk back stepping forward | P1 1580, P3 1681, P6 1580 |
| M10 | solution: the walk forward paying previousCost | P1 1361, P3 1609, P6 1361 |

## Benchmarks

The bench runs the ★ arm on two strings of 10^5 random letters, the
constraints' most, and two rows of costs up to 10^9, drawn once; then
240 rounds, the r-th with the costs moved r letters on, in all five
languages. Every implementation prints `240 rounds over 100000 letters:
sum 77946744094050993, checksum 69485826`. C and Go keep the prefix
sums in arrays on the stack; Kāra and Rust in vectors, as the ★ arm
does.

BENCHTAB

## Verification

All five arms print the same output as `shift.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

All four arms of my own checked clean as written: `s.bytes().iter()
.zip(t.bytes().iter())` with `(a - b'a') as i64`, an `if` as an index,
`Vec.filled(26, [0; 26])` typed `Vec[Array[i64, 26]]` and written
`cost[from][to] = ..`, `(c as i64) - 97` on a `char`, a step of -1
wrapped with `(at + step + 26) % 26`, and a `struct` built by an
associated function and read through a `self` method taking `char`s.
The harness, written with `char.from_u32(..)`, drew E0236: Kāra's
`char` has `try_from`, which returns a `Result`, and `karac fix` wrote
`char.try_from(..).ok()`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 24 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<i32>` became `Vec[i32]`; `as_bytes()` became `bytes()`;
`(s[i] - b'a') as usize` became `as i64`; `next_cost[j] as i64` and
`previous_cost[j] as i64` lost their casts, the `i32` widening by
itself; and in the glue `&String` and `&Vec<i64>` became `ref`,
`s.clone()` and `t.clone()` lost their `.clone()`, `|&x|` lost its `&`
and `Solution::` became `Solution.`. `let (s, t) = (..)`, `fwd.min(bwd)`
and `j = (j + 25) % 26` passed as written.
