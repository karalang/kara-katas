# 3147. Taking Maximum Energy From the Mystic Dungeon

In a mystic dungeon, `n` magicians are standing in a line. Each
magician has an attribute that gives you energy; some give negative
energy, which means taking energy from you. You have been cursed in such
a way that after absorbing energy from magician `i`, you will be
instantly transported to magician `(i + k)`. This process will be
repeated until you reach the magician where `(i + k)` does not exist.
In other words, you will choose a starting point and then teleport with
`k` jumps until you reach the end of the magicians' sequence, absorbing
all the energy during the journey. You are given an array `energy` and
an integer `k`. Return the maximum possible energy you can gain.

```
energy = [5, 2, -10, -5, 1], k = 3  ->  3
energy = [-2, -3, -1],       k = 2  ->  -1
```

**Constraints:** `1 <= energy.length <= 10^5`,
`-1000 <= energy[i] <= 1000`, `1 <= k <= energy.length - 1`.

## Approaches

The starts `i, i + k, i + 2k, ...` all lie on one chain, one chain for
each remainder mod `k`, and a start's gain is the sum of its chain from
there to the end: the answer is the largest suffix sum of any chain.

| file | mechanism |
|---|---|
| `dungeon.kara` ★ | the gain from `i` is `energy[i]` plus the gain from `i + k`, so one pass from the end fills every start's gain and the largest is kept. O(n) |
| `dungeon_chains.kara` | each chain collected with `step_by(k)` and walked from its far end with a running sum, every partial sum a candidate. O(n) |
| `dungeon_forward.kara` | each chain's whole sum first, then the line walked from the front, a start's gain being its chain's whole sum less what came before it. O(n) |
| `dungeon_rows.kara` | the energies laid right-aligned in rows of `k`, so each column is a chain and the last row ends every chain; a row of running sums climbs from the bottom row up, each row adding itself to the sums below. O(n) |
| `dungeon_solution.kara` | a Rust solution as LeetCode's Rust users write it: the `energy` vector taken `mut` and folded into itself from the end, `energy[i] += energy[i + k]`, then `*energy.iter().max().unwrap()`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 100000
energies of -1000 to 1000, the constraints' most and widest, with jumps
of 1, 317 and 99999; then 3000 random dungeons of 2 to 12 energies of
-10 to 10 with a jump of 1 to `n - 1`, totalled and folded into a
checksum (each answer raised by 1000 first, so the fold stays
non-negative). `dungeon.py` mirrors the ★ arm, and its output is
byte-identical.

```
3 -1
100000 energies: 63187 24584 1000
3000 random dungeons: energy sum 25470, checksum 873578298
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: from every start the jumps of `k` are taken one by one
until they leave the line, the energies on the way summed, and the
largest sum kept. It draws 2000 random dungeons of 2 to 12 energies of
-10 to 10 with jumps of 1 to `n - 1`, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | `k` energies of -1000 put in front: the same answer |
| P3 | every energy doubled: twice the answer |
| P4 | at least each of the last `k` energies (starts that jump out at once) |
| P5 | `k` zeros put after: the larger of the answer and 0 |
| P6 | each arm agrees with at least three of the other four |

P2 holds because each new start joins the chain of an old one, `-1000`
before it, and so gains less. P5: each old start's chain gains only a
0, and the new starts gain 0.

The differential prints `2000 dungeons, energy sum 17269: checksum
799053219, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same dungeons, the largest
`sum(energy[i::k])`, gives the same sum and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a start's gain taken without its own energy | P1 1960, P4 1577, P6 1960 |
| M2 | ★: the jump taken one short | P1 1458, P4 165, P6 1458 |
| M3 | chains: only the whole chain counted, not its tails | P1 712, P2 2000, P4 547, P5 368, P6 712 |
| M4 | chains: the last energy left out of its chain | P1 1046, P4 385, P5 1016, P6 1046 |
| M5 | forward: a start's own energy taken out of its gain | P1 1311, P2 1129, P4 445, P6 1311 |
| M6 | forward: every start read as the first of its chain | P1 712, P2 2000, P4 547, P5 368, P6 712 |
| M7 | rows: the rows aligned to the left, not the right | P1 525, P2 525, P6 525 |
| M8 | rows: the top row, shorter than k, left out | P1 373, P2 373, P6 373 |
| M9 | solution: the starts within k of the front never extended | P1 969, P2 969, P6 969 |
| M10 | solution: the fold run forwards, from the front | P1 491, P6 491 |

## Benchmarks

The bench runs the ★ arm on eight dungeons of 100000 energies of -1000
to 1000, the constraints' most and widest, with jumps of 1, 2, 7, 64,
317, 1000, 50000 and 99999; all drawn before any is answered, each
answered 40 rounds over, in all five languages. Every implementation
prints `8 dungeons of 100000 energies, 40 rounds: checksum 85649518`.

BENCHTAB

## Verification

All five arms print the same output as `dungeon.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 13 fixes; a second run found nothing left. `struct
Solution {}` was added; the `mut energy: Vec<i32>` parameter became
`energy: own Vec[i32]`, rebound with `let mut energy = energy;` (the
same shape as kata 3132's open `karac build` miscompile, which does not
show here: the build at -O2 prints the same as every other lane);
`k as usize` became `k as i64`; and in the glue `Vec<i64>` and
`Vec<i32>` became `Vec[i64]` and `Vec[i32]`, `|&x|` became `|x|`,
`Solution::` became `Solution.`, and the `as i64` on the result was
dropped. `*energy.iter().max().unwrap()` and the `as i32` casts were
kept as written.
