# 3492. Maximum Containers on a Ship

You are given a positive integer `n` representing
an `n x n` cargo deck on a ship. Each container
weighs exactly `w`, and the total weight of all
containers loaded must not exceed `maxWeight`.
Return the maximum number of containers that can
be loaded onto the ship.

```
n = 2, w = 3, maxWeight = 15     ->  4
n = 3, w = 5, maxWeight = 20     ->  4
```

**Constraints:** `1 <= n <= 1000`;
`1 <= w <= 1000`; `1 <= maxWeight <= 10^9`.
Each arm is `fn max_containers(n: i64, w: i64,
max_weight: i64) -> i64` (the solution arm as
`Solution.max_containers`; the brute arm as
`max_containers_brute`), keeping LeetCode's own
method name (`maxContainers`) for the question.

## Approaches

Two independent bounds cap the count, and both
are attainable at once: the deck has `n * n`
cells, and `k` containers weigh exactly `k * w`,
so the budget admits at most `maxWeight / w`
containers (integer division). Loading the
smaller of the two bounds' worth of containers
violates neither, so it is the answer; the only
question each arm answers differently is how it
finds that count. The constraint extremes meet
exactly: `n = 1000, w = 1000, maxWeight = 10^9`
fills all `10^6` cells at exactly the budget.

| file | mechanism |
|---|---|
| `maximum_containers_on_a_ship.kara` ★ | the closed form `(n * n).min(max_weight / w)` -- deck bound against weight bound, no loop at all; O(1) time, O(1) space |
| `maximum_containers_on_a_ship_solution.kara` | the Solution template's arm: binary-search the largest feasible count `k` in `0..=n * n`, where feasible means `k <= n * n` and `k * w <= max_weight` (feasibility is monotone in `k`, upper midpoint so the interval shrinks); no division; O(log(n * n)) time |
| `maximum_containers_on_a_ship_brute.kara` | load one container at a time, tracking count and total weight, stopping when the deck is full or the next container would bust the budget (all containers weigh the same, so no later one would fit either); no division, no search; O(answer) time |
| `differential.kara` | the three arms against a literal oracle that walks the deck cell by cell row-major, loading a container onto each cell while the running total plus `w` stays within budget, fourteen more properties |

Idiomatic probing notes. Everything probed worked
as written: the `i64` method `(n * n).min(...)`
(the mirror of the `.max` other katas use),
integer division truncating toward zero on the
positive operands here (`max_weight / w`, and the
binary search's `(lo + hi + 1) / 2` upper
midpoint), the `while count < deck and total + w
<= max_weight` compound loop condition in the
brute arm, indexing a `Vec[i64]` of deck sizes in
the harness's big grid, and the differential's
`(want + 1).min(deck)` and `if max_weight >= w
{ 1 } else { 0 }` expression. No feature gap
found; nothing here needs a ledger row.

All three arms print the same 3 lines: the two
examples above plus a container too heavy for the
budget (`n = 1, w = 7, maxWeight = 6` -> `0`), a
single exact cell (`1, 1, 1` -> `1`), the two
constraint-corner full decks (`1000, 1000, 10^9`
and `1000, 1, 10^9`, both `1000000` -- the first
exactly budget-bound as well), a weight-bound
`3, 4, 30` -> `7` and a near-full `10, 3, 299`
-> `99` (flattened: `4 4 0 1 1000000 1000000 7
99`); a big case, `n` in `{10, 100, 1000}` crossed
with `w` in `1..=10` and `maxWeight = 654321 -
23456 * w`, folding each answer into the checksum
-- the small decks are deck-bound, the `n = 1000`
row weight-bound, and the brute arm loads at most
about 1.8 million containers across the grid --
which answers `big case: checksum 736673854`; and
1000 random cases from the LCG (seed 3492: `n` in
`1..=50` and `w` in `1..=50` drawn first, then
`maxWeight` composed from two draws and folded
into `1..=100000`, so deck-bound and weight-bound
answers are both common) (`1000 random cases:
checksum 71134950`). The checksums fold in each
answer as `check = (check * 131 + got) %
1000000007` (answers are non-negative, so no
offset is needed).
`maximum_containers_on_a_ship.py` mirrors the ★
arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: walk the deck cell by cell,
row-major, and put a container on each cell while
the running total plus one more container of
weight `w` stays within `maxWeight` -- no deck
bound as a number, no division, no search, just
the statement loaded by hand. 1000 random cases
from the LCG (seed 3492: `n` in `1..=12` and `w`
in `1..=20` drawn first, then `maxWeight`
composed from two draws and folded into
`1..=500`, so empty ships, weight-bound and
deck-bound answers are all common).

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | the answer lies between an empty ship and a full deck, `0..=n * n` |
| P3 | the answer is feasible: `want * w <= maxWeight` |
| P4 | the answer is maximal: `want == n * n` or `(want + 1) * w > maxWeight` |
| P5 | one more container's worth of budget buys exactly one more container, unless the deck is full |
| P6 | a bigger deck never holds fewer |
| P7 | heavier containers never fit more |
| P8 | scaling `w` and `maxWeight` by the same factor (2x, and 3x with a sub-container remainder) changes nothing |
| P9 | a budget of exactly `n * n * w` fills the deck; one unit less leaves one cell empty |
| P10 | a container heavier than the whole budget never loads; a single cell holds one exactly when it fits |
| P11 | an exact multiple `n * w` of budget buys exactly `n` containers |
| P12 | only whole containers count: trimming the budget to `want * w`, or padding it by less than `w`, keeps the answer |
| P13 | one more unit of budget never loses a container |
| P14 | doubling the side quadruples the deck, and a budget for all of it fills it |
| P15 | the arms agree |

All 22,000 checks pass: `1000 cases: checksum
85998795, 22000 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer as in
the harness.

## Benchmarks

The bench runs the ★ arm on 5,000,000 random
queries (`n` in `1..=1000`, `w` in `1..=1000`,
`maxWeight = 1 + 30517 * r` for an LCG draw `r`
in `0..32767`, so up to `999950540`) from the LCG
(seed 3492), folding each answer into the
checksum. Every implementation prints `5000000
random cases: checksum 407533674`; that sink was
verified identical across the Kara, Rust
(including overflow-checks), C and Python
mirrors, and `bench.sh` checks the compiled Kara
sink against the mirrors before timing.
Generation is inside the timed region for every
implementation; per query it draws `n`, `w` and
`maxWeight` and then evaluates the closed form,
so generation (three LCG steps) is most of the
work and the arm itself is a multiply, a division
and a min. The Python mirror inlines the LCG step
so it finishes in seconds. The Go mirror is
written but untested -- no Go toolchain on this
machine.

BENCHTAB

Measured by hand under the build lock (waited 1021s behind bugs-c; load about 1.7, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 46 ms, Rust 45 ms (46 ms overflow-checks), C 56 ms, Python 6.25 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.