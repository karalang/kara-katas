# 3207. Maximum Points After Enemy Battles

You are given an integer array `enemyEnergies` denoting the energy
values of various enemies, and an integer `currentEnergy` denoting the
amount of energy you have initially. You start with 0 points, and all
the enemies are unmarked initially. You can perform either of the
following operations **zero** or multiple times to gain points:

- Choose an **unmarked** enemy, `i`, such that `currentEnergy >=
  enemyEnergies[i]`. By choosing this option: you gain 1 point, and
  your energy is reduced by the enemy's energy, `currentEnergy =
  currentEnergy - enemyEnergies[i]`.
- If you have **at least** 1 point, you can choose an **unmarked**
  enemy, `i`. By choosing this option: your energy increases by the
  enemy's energy, `currentEnergy = currentEnergy + enemyEnergies[i]`,
  and the enemy `i` is **marked**.

Return an integer denoting the **maximum** points you can get in the
end by optimally performing operations.

```
enemyEnergies = [3, 2, 2],  currentEnergy = 2   ->  3
enemyEnergies = [2],        currentEnergy = 10  ->  5
```

**Constraints:** `1 <= enemyEnergies.length <= 10^5`, `1 <=
enemyEnergies[i] <= 10^9`, `0 <= currentEnergy <= 10^9`.

## Approaches

Fighting never marks an enemy, so every point is best won on the
weakest, and once one point is won every other enemy can be marked for
its energy. The arms differ in how they reach the total.

| file | mechanism |
|---|---|
| `points.kara` ★ | the closed form: none when the energy is below the weakest, else `(energy + sum - weakest) / weakest`, the weakest found with `min` and the sum with `sum`. O(n) |
| `points_greedy.kara` | the battles played out on a sorted copy: as many points as the energy allows on the weakest, then the strongest left marked, until only the weakest is unmarked. O(n log n) |
| `points_heap.kara` | the enemies in a `PriorityQueue` popping the weakest first: the first popped is kept to fight, the rest popped and marked one by one, the points won after each. O(n log n) |
| `points_fold.kara` | the weakest and the sum found together by one `fold` over a tuple, and the first win held as an `Option` read with `match`. O(n) |
| `points_solution.kara` | a Rust solution as LeetCode's Rust users write it: `*enemy_energies.iter().min().unwrap() as i64` and the sum mapped to `i64`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (energy short of every enemy, energy exactly the weakest, and one
enemy of 1 with no energy); 100000 enemies, the constraints' most (all
10^9 with energy 10^9, of 1 to 10^9 with energy 10^9, and one enemy of
1 among the rest of 5 * 10^8 to 10^9 with energy 1); then 3000 random
cases of 1 to 40 enemies, half of 1 to 10^9 and half of 1 to 9, with an
energy of 0 to the same, folded into a checksum. `points.py` mirrors
the ★ arm, and its output is byte-identical.

```
[3, 5, 0, 4, 0]
[100000, 6241826795, 73631159022722]
3000 random cases: point sum 6520556, checksum 743644118
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every sequence of moves is searched, a state being the
enemies marked, the energy left and whether a point is held; from it
any unmarked enemy the energy covers can be fought for a point, or,
with a point held, any unmarked enemy marked for its energy. The most
points over all sequences is the answer, each state's best kept in a
`Map` keyed by a tuple. It draws 2000 random cases of 1 to 5 enemies of
1 to 6 and an energy of 0 to 8, all before any arm answers.

| | property |
|---|---|
| P1 | the points are the literal reading's |
| P2 | the enemies reversed: the same points |
| P3 | every energy, the enemies' and the current, tripled: the same points |
| P4 | one more unit of current energy: no fewer points |
| P5 | at most `(energy + sum) / weakest`, and none exactly when the energy is below every enemy |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, point sum 14224: checksum
322921933, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same cases, every reachable state
of (marked, energy, points) walked, gives the same sum and checksum. On
a failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the weakest's energy counted in the sum to spend | P1 1494, P6 1494 |
| M2 | ★: the strongest taken as the one to fight | P1 1203, P5 549, P6 1203 |
| M3 | greedy: each enemy marked one place too weak | P1 1105, P6 1105 |
| M4 | greedy: the energy never spent on the points | P1 1269, P5 1148, P6 1269 |
| M5 | heap: each marked enemy giving one less | P1 1099, P3 837, P6 1099 |
| M6 | heap: energy exactly the weakest winning nothing | P1 219, P5 219, P6 219 |
| M7 | fold: the sum starting at 1 | P1 1012, P3 1012, P6 1012 |
| M8 | fold: the weakest taken one too strong | P1 1429, P3 1139, P5 261, P6 1429 |
| M9 | solution: energy exactly the weakest winning nothing | P1 219, P5 219, P6 219 |
| M10 | solution: the first enemy left out of the sum | P1 1494, P2 909, P5 116, P6 1494 |

## Benchmarks

The bench runs the ★ arm on 20 cases of 100000 enemies of 1 to 10^9,
the constraints' most, with an energy of 0 to 10^9, all drawn before
any is answered, each answered 100 rounds over, in all five languages.
Every implementation prints `20 cases of 100000 enemies, 100 rounds:
point sum 100203038330600, checksum 713270025`.

BENCHTAB

## Verification

All five arms print the same output as `points.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The four arms of my own checked clean as written: `iter().min()` on a
borrowed `Vec`, `%=` on the energy, `PriorityQueue.new()` popped in a
`while let`, and a `fold` over a `(i64, i64)` seeded with `i64.MAX`.
The harness first gave the third large case no energy, which answers 0
and tests nothing; it was given an energy of 1.

LeetCode's Rust template, with the glue, took one `karac fix` run, which
reported 11 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<i32>` became `Vec[i32]`; the two `current_energy as i64`
casts were warned as unnecessary (`lossless_cast`: an `i32` widens to
`i64` implicitly) and dropped; and in the glue `&Vec<i64>` became `ref
Vec[i64]`, the `|&x|` patterns lost their `&` and `Solution::` became
`Solution.`. The `*` before `enemy_energies.iter().min().unwrap()`, the
`x as i64` in the sum and the `as i32` casts in the glue passed as
written.
