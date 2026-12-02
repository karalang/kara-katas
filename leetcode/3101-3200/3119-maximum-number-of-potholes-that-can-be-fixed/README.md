# 3119. Maximum Number of Potholes That Can Be Fixed

You are given a string `road` of `'x'` (a pothole) and `'.'` (smooth
road), and an integer `budget`. In one repair operation you can fix
`n` consecutive potholes for a price of `n + 1`. Return the maximum
number of potholes that can be fixed such that the sum of the prices
of all the fixes doesn't go over the budget.

```
road = "..",          budget = 5   ->  0
road = "..xxxxx",     budget = 4   ->  3
road = "x.x.xxx...x", budget = 14  ->  6
```

**Constraints:** `1 <= road.length <= 10^5`; `1 <= budget <= 10^5 + 1`;
`road` consists only of `'.'` and `'x'`.

## Approaches

Every repair pays one coin over the potholes it fixes, so the fewer
repairs the better: take the longest runs first, each whole while the
money lasts, and the first run that does not fit is fixed as far as
the money left goes (all of it but the extra coin), which ends the work.

| file | mechanism |
|---|---|
| `holes.kara` ★ | the runs counted by length in a `Vec.filled`, then walked from the longest down: whole runs while they fit, the first that does not cut to the money left. O(n) |
| `holes_heap.kara` | the runs in a largest-first `PriorityQueue`, popped while money is left. O(n + r log r) for r runs |
| `holes_sort.kara` | the runs split out of the road with `split(".")`, the empty pieces filtered out, sorted longest first and the money spent down the list. O(n log n) |
| `holes_tally.kara` | the runs tallied in a `SortedMap` from length to how many, walked from the longest key down: as many whole runs of a length as the money covers bought at once, the rest of the money on one cut run. O(n + r log r) for r distinct lengths |
| `holes_solution.kara` | a Rust solution as LeetCode's Rust users write it: the runs counted into `vec![0; n + 1]`, then as many whole runs of each length as the budget buys at once, and the rest of the money on a cut run; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; a road of
100000 places, about seven in ten potholes, at budgets 1000, 30000 and
100001; then 20000 random roads of 1 to 40 places with budgets 1 to
30, the potholes fixed summed and a checksum. `holes.py` mirrors the ★
arm, and its output is byte-identical.

```
0 3 6
952 26899 69934
20000 random roads: pothole sum 128169, checksum 63634918
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every set of potholes is formed, its price is one more
than the length of each block of neighbouring places in it, and the
largest set the budget pays for wins. It draws 2000 random roads of 1
to 10 places with budgets 1 to 14, all before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | one more coin: the same count or one more |
| P3 | never more potholes than the road has, nor more than the budget less one, nor fewer than none |
| P4 | the road read backwards: the same count |
| P5 | the road written twice with a place between and twice the money: at least twice the count |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 roads, pothole sum 4216: checksum
30458404, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same roads, every
`combinations` of potholes, gives the same sum and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M9 first kept the empty pieces between dots as
runs of 0, but sorted longest first they come after every real run,
where nothing is left to spend, so it changed no answer; it was replaced
by the one listed.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the run at the road's end never counted | P1 804, P4 591, P6 804 |
| M2 | ★: a repair costs only its length | P1 83, P6 83 |
| M3 | ★: the shortest runs taken first | P1 78, P6 78 |
| M4 | heap: the run never ended at a place without a pothole | P1 666, P3 586, P4 413, P6 666 |
| M5 | heap: a cut run fixed to the last coin, nothing kept for the extra | P1 213, P2 92, P3 199, P5 157, P6 213 |
| M6 | tally: the run at the road's end never tallied | P1 804, P4 591, P6 804 |
| M7 | tally: whole runs priced at their length alone | P1 156, P2 62, P3 93, P5 7, P6 156 |
| M8 | sort: the runs sorted shortest first | P1 78, P6 78 |
| M9 | sort: the walk not stopped when the money is down to one coin | P1 198, P3 64, P6 198 |
| M10 | solution: a cut run given all the money left | P1 213, P2 92, P3 199, P5 157, P6 213 |

## Benchmarks

The bench runs the ★ arm on 10 roads of 1000000 places, built first,
with a pothole density of one to nine tenths, each asked at budgets
1000, 100000 and 700000, in all five languages, every answer folded
into the checksum. Every implementation prints `10 roads of 1000000
places at three budgets: checksum 496477131`.

BENCHTAB

## Verification

All five arms print the same output as `holes.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The sort arm and a knapsack arm (the most potholes fixed for each
amount spent, every run fixed for any part of it) were first written
with `road.split('.')`; `karac check` refuses the `char` with E0200 and
says to write the string literal `"."`, and `karac fix` made that change
in both. The knapsack arm then gave the same output under `karac run`,
but its O(n budget) work on the 100000-place road did not finish under
`karac __mir-run` in the lane's 300 seconds, so it was replaced by the
tally arm, which checked clean as written. The
differential first read its budget out of the tuple with `let budget
= *budget;`; `karac check` refuses the `*` on a copied `i64` with
E0209, and `karac fix` dropped it and then the binding, which had
become `let budget = budget;`. The ★ and heap arms checked clean as
written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 9 fixes; a second run found nothing left. `struct
Solution {}` was added; `vec![0; n + 1]` became `Vec.filled(n + 1,
0i32)`; `let mut ans = 0` was given its `i32`; `&&` became `and`;
and in the glue `&String` became `ref String`, `Solution::` became
`Solution.`, the `.clone()` of the road and the `as i64` on the
result were dropped.
