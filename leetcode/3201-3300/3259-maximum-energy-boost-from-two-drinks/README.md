# 3259. Maximum Energy Boost From Two Drinks

You are given two integer arrays `energyDrinkA` and `energyDrinkB` of
the same length `n`, representing the energy boosts per hour provided by
two different energy drinks. You want to maximize your total energy
boost by drinking one energy drink per hour. However, if you want to
switch from consuming one energy drink to the other, you need to wait
for one hour to cleanse your system (meaning you won't get any energy
boost in that hour). Return the maximum total energy boost you can gain
in the next `n` hours. Note that you can start consuming either of the
two energy drinks.

```
energyDrinkA = [1, 3, 1], energyDrinkB = [3, 1, 1]  ->  5
energyDrinkA = [4, 1, 1], energyDrinkB = [1, 1, 3]  ->  7
```

**Constraints:** `n == energyDrinkA.length == energyDrinkB.length`, `3
<= n <= 10^5`, `1 <= energyDrinkA[i], energyDrinkB[i] <= 10^5`.

## Approaches

The most energy ending with drink A at hour `i` is A's energy then plus
the better of A's best at hour `i - 1` and B's best at hour `i - 2`,
the hour between lost to the switch; the same for B.

| file | mechanism |
|---|---|
| `boost.kara` ★ | the recurrence rolled: four numbers carry the two bests at the last two hours. O(n) |
| `boost_table.kara` | the same as a full table, `best_a` and `best_b`, with the first two hours set directly. O(n) |
| `boost_suffix.kara` | the recurrence run backwards over two hours of zero padding: the most energy from hour `i` to the end when hour `i` drinks A. O(n) |
| `boost_states.kara` | a four-state machine as an `enum State` (drink A, drink B, and a rest on the way to each), every state's best carried hour to hour along its allowed moves. O(n) |
| `boost_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `vec![[0i64; 2]; n + 2]` table shifted by two so the first hours need no special case; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (two equal arrays, a switch worth one lost hour, and two switches
worth it), on one line; 100000 hours, the constraints' most (random
energy from 1 to 100000, blocks of 1000 hours in which one drink is far
better, and one drink better by one everywhere), on one line; then
3000 random pairs of 3 to 40 hours with energy from 1 to 20, folded
into a sum and a checksum. `boost.py` mirrors the ★ arm, and its output
is byte-identical.

```
[5, 7, 6, 20, 40]
[5576289553, 9990100000, 200000]
3000 random pairs: energy sum 754322, checksum 790891690
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every plan giving each hour drink A, drink B or nothing,
all `3^n` of them, kept when each change of drink has an hour of
nothing somewhere between the two drinks, its energy summed. It draws
2000 random pairs of 3 to 8 hours with energy from 1 to 9, all before
any arm answers.

| | property |
|---|---|
| P1 | the energy is the literal reading's |
| P2 | the drinks swapped: the same energy |
| P3 | the hours reversed: the same energy |
| P4 | every energy tripled: the energy tripled |
| P5 | no less than the better drink kept all along, no more than the better drink every hour |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 pairs, energy sum 61951: checksum 73372037, 60000 checks
over 5 arms: 0 failures` under every lane in Verification. A Python
reading of the same pairs, over every plan from `itertools.product`,
gives the same sum and checksum. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a switch to A with no hour lost | P1 985, P2 1470, P3 1470, P6 985 |
| M2 | ★: only plans ending on A returned | P1 921, P2 1872, P3 842, P5 825, P6 921 |
| M3 | table: hour 0 left out of A's best at hour 1 | P1 915, P2 1783, P3 786, P5 846, P6 915 |
| M4 | table: a switch to B with no hour lost | P1 842, P2 1336, P3 1295, P6 842 |
| M5 | suffix: a switch from A with no hour lost | P1 992, P2 1470, P3 1470, P6 992 |
| M6 | suffix: B's plans taken from hour 1, not hour 0 | P1 913, P2 1881, P3 899, P5 821, P6 913 |
| M7 | states: drink A followed straight by drink B | P1 992, P2 1470, P3 1470, P6 992 |
| M8 | states: a rest hour earning A's energy | P1 1414, P2 1065, P6 1414 |
| M9 | solution: a switch to A with no hour lost | P1 985, P2 1470, P3 1470, P6 985 |
| M10 | solution: B's best taken one hour early | P1 921, P2 1872, P3 899, P5 822, P6 921 |

## Benchmarks

The bench runs the ★ arm on 36 pairs of 100000 hours, the constraints'
most, energy from 1 to 100000, all drawn before any is answered, in all
five languages. Every implementation prints `36 pairs of 100000 hours:
energy sum 200650838223, checksum 410460069`.

BENCHTAB

## Verification

All five arms print the same output as `boost.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

All four arms of my own checked clean as written. The states arm's `enum
State` with a `match` on `states[from]` that yields a fixed array of
moves, `best = next` over two `[i64; 4]`-shaped array literals, and `for
(from, total) in best.iter().enumerate()` passed as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 18 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<i32>` became `Vec[i32]`; `vec![[0i64; 2]; n + 2]` became
`Vec.filled(n + 2, [0; 2])`, the `redundant_suffix` lint dropping the
`i64`, which is the default for the literal; each `energy_drink_a[i] as
i64` lost its cast to the `lossless_cast` lint, since an `i32` widens to
the `i64` on the left implicitly; and in the glue `&Vec<i64>` became
`ref Vec[i64]`, `|&v|` lost its `&` and `Solution::` became `Solution.`.
The table's chained indexing `f[i + 2][0]` and the `.max` calls passed
as written.
