# 3186. Maximum Total Damage With Spell Casting

A magician has various spells. You are given an array `power`, where
each element represents the damage of a spell. Multiple spells can have
the same damage value. It is a known fact that if a magician decides to
cast a spell with a damage of `power[i]`, they cannot cast any spell
with a damage of `power[i] - 2`, `power[i] - 1`, `power[i] + 1`, or
`power[i] + 2`. Each spell can be cast only once. Return the maximum
possible total damage that a magician can cast.

```
power = [1, 1, 3, 4]  ->  6
power = [7, 1, 6, 6]  ->  13
```

**Constraints:** `1 <= power.length <= 10^5`, `1 <= power[i] <= 10^9`.

## Approaches

Casting one spell of a damage never blocks another of the same damage,
so the spells collapse to distinct damages, each worth its total; then
it is a take-or-skip choice over the damages in order, a taken damage
reaching back only to damages more than 2 below it.

| file | mechanism |
|---|---|
| `damage.kara` ★ | the sorted spells collapsed to distinct damages and totals; `best[i + 1]` skips damage `i` or adds its total to the best over the damages more than 2 below, found by a pointer that only moves forward. O(n log n) |
| `damage_search.kara` | the totals in a `Map`, its keys sorted, the compatible prefix for each damage found by `partition_point`. O(n log n) |
| `damage_floor.kara` | the totals in a `SortedMap`, the best so far in a second `SortedMap` keyed by damage, read at the largest damage at most 3 below with `floor`. O(n log n) |
| `damage_backward.kara` | the same choice from the largest damage down, `from[i]` jumping to the first damage more than 2 above, found by a pointer moving down. O(n log n) |
| `damage_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `HashMap` of counts, its keys sorted, and for each key a scan back to the first compatible one; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (`[5]`; 1 to 5, where 2 and 5, 7 in all, beat 1 and 5; and 10^9
three times, all of which can be cast); three arrays of 100000 spells,
the constraints' longest, of 1 to 10^9, of 1 to 100000 and of 1 to 10;
then 3000 random arrays of 1 to 12 spells of 1 to 15, folded into a
checksum. `damage.py` mirrors the ★ arm, and its output is
byte-identical.

```
[6, 13, 5, 7, 3000000000]
[46843331730288, 2604108952, 220724]
3000 random arrays: damage sum 100787, checksum 687350328
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every set of spells is tried, the bits of a mask
choosing them, kept when no two chosen damages differ by 1 or 2, and the
largest sum wins. It draws 2000 random arrays of 1 to 10 spells of 1 to
12, all before any arm answers.

| | property |
|---|---|
| P1 | the damage is the literal reading's |
| P2 | the array reversed: the same damage |
| P3 | every spell written twice: twice the damage |
| P4 | a spell of 1000 appended, far from every other: 1000 more |
| P5 | at least all the spells of any one damage, at most every spell |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, damage sum 47516: checksum
753876849, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same arrays, the same masks,
gives the same sum and checksum. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a damage 2 below counted as compatible | P1 1189, P6 1189 |
| M2 | ★: a damage never skipped | P1 407, P5 90, P6 407 |
| M3 | search: a damage 3 below counted as clashing | P1 981, P6 981 |
| M4 | search: one spell per damage | P1 1149, P3 2000, P5 409, P6 1149 |
| M5 | floor: a damage 2 below counted as compatible | P1 1189, P6 1189 |
| M6 | floor: a damage never skipped | P1 407, P5 90, P6 407 |
| M7 | backward: a damage 2 above counted as compatible | P1 1189, P6 1189 |
| M8 | backward: one spell per damage | P1 1149, P3 2000, P5 409, P6 1149 |
| M9 | solution: a damage 2 below counted as compatible | P1 1189, P6 1189 |
| M10 | solution: one spell per damage | P1 1149, P3 2000, P5 409, P6 1149 |

## Benchmarks

The bench runs the ★ arm on 12 arrays of 100000 spells, the
constraints' longest, alternately of 1 to 10^9 and of 1 to 100000, all
drawn before any is answered, each answered 8 rounds over, in all five
languages. Every implementation prints `12 arrays of 100000 spells, 8
rounds: damage sum 2247493875591680, checksum 880867316`.

BENCHTAB

## Verification

All five arms print the same output as `damage.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 24 fixes; a second run found nothing left. The `use
std::collections::HashMap;` line was dropped and `struct Solution {}`
added; each `Vec<..>` became `Vec[..]`, `HashMap<i64, i64>` became
`Map[i64, i64]` and `HashMap::new()` `Map.new()`; `for &p` lost its `&`,
and the `as i64` on `p` and on `i` were dropped, an `i32` widening on
its own and a length already being `i64`; `vec![0i64; n]` became
`Vec.filled(n, 0)`; `&&` became `and`; `cnt[&x]` became `cnt[x]`; and
in the glue `|&x|` lost its `&` and `Solution::` became `Solution.`.
The `*cnt.entry(..).or_insert(0) += 1`, `cnt.keys().cloned()`, the
`x as i32` cast and the `j as usize` index casts were kept as written.
