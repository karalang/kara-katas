# 3494. Find the Minimum Amount of Time to Brew Potions

You are given integer arrays `skill` (length
`n`) and `mana` (length `m`). `n` wizards must
brew `m` potions in order; each potion passes
through all the wizards sequentially, wizard `i`
taking `skill[i] * mana[j]` time on potion `j`.
The brewing is synchronized: a potion must be
passed to the next wizard immediately after the
current wizard finishes, with no waiting inside
the chain, so the start of a potion on the first
wizard may have to be delayed until every wizard
can take it in turn. Return the minimum total
time to brew all the potions.

```
skill = [1,5,2,4], mana = [5,1,4,2]  ->  110
skill = [1,1,1], mana = [1,1,1]      ->  5
skill = [1,2,3,4], mana = [1,2]      ->  21
```

**Constraints:** `1 <= n, m <= 5000`; `1 <=
skill[i], mana[j] <= 5000`. Each arm is `fn
minimum_time(skill: Vec[i64], mana: Vec[i64]) ->
i64` (the solution arm as
`Solution.minimum_time`; the brute arm as
`minimum_time_brute`), keeping LeetCode's own
method name (`minimumTime`) for the question.
Answers reach roughly `5000 * 5000 * 5000`, so
`i64` throughout.

## Approaches

Once potion `j` starts on wizard 0 at time
`S[j]`, synchronization fixes everything: it
reaches wizard `i` at `S[j] + pref[i] * mana[j]`,
where `pref[i]` is the sum of `skill[0..i]`. The
only choice is each start time, and wizard `i`
forces `S[j + 1] + pref[i] * mana[j + 1] >= S[j]
+ pref[i + 1] * mana[j]`. The three arms differ
in how they find the earliest feasible starts:
closed-form gaps, a simulated finish-time state,
and a literal one-step-at-a-time search.

| file | mechanism |
|---|---|
| `brew_potions.kara` ★ | prefix skills and closed-form gaps: `pref` is built by chaining `0` onto a `scan` of running skill sums, each adjacent pair's gap `S[j + 1] - S[j]` is the maximum over wizards `i` of `mana[j] * pref[i + 1] - mana[j + 1] * pref[i]` (nested `map`/`max`/`sum` over ranges), and the answer is the gaps plus the last potion's run `pref[n] * mana[m - 1]`; O(n · m) time, O(n) space |
| `brew_potions_solution.kara` | the Solution template's arm: simulate the pipeline with each wizard's finish time for the previous potion (`free`, always one synchronized run apart); a forward pass pushes a clock through the wizards for the next potion, raising it to `free[i]` whenever it would arrive before wizard `i` is done -- the raising is exactly the start delay needed -- then a backward pass recovers every earlier wizard's finish time by subtracting the next wizard's work; the answer is `free[n - 1]` after the last potion; O(n · m) time, O(n) space |
| `brew_potions_brute.kara` | no prefix array, no gap formula, no finish-time state: the first potion starts at 0 and each later potion's start is searched literally, candidate times tried one unit at a time from the previous start, a candidate accepted exactly when walking the wizards with the running skill offset shows the potion never arrives before that wizard finished the previous potion; the answer is the last start plus the last potion's run; O(answer · n) candidate checks |
| `differential.kara` | the three arms against a literal oracle (each start time is the maximum bound the definition imposes against *every* earlier potion, offsets re-summed from the raw entries each time), twelve more properties |

Idiomatic probing notes. Everything probed worked
as written: prefix sums as `[0].iter().cloned()
.chain(skill.iter().scan(0, |acc, s| Some((acc +
s, acc + s)))).collect()` -- `scan` takes the
Rust-style `Option[(state, output)]` closure, and
`chain` needs the `.cloned()` because `[0].iter()`
yields `ref i64` while the scan yields `i64`
(without it: `error[E_WHERE_CLAUSE_ASSOC_TYPE_EQ_
NOT_SATISFIED]: associated-type bound 'J.Item =
ref i64' is not satisfied ... '.cloned()' turns
an iterator of 'ref T' into one of 'T'`) -- the
gap scan as nested range `map`s with `.max()
.unwrap_or(0)` inside and `.sum()` outside,
`Vec.filled(n, 0)` for the finish times, the
backward pass as `for i in (0..n - 1).rev()`,
`i64`'s `.max(...)` method for the forward clock,
`skill.iter().sum()` / `.max().unwrap_or(0)`,
`map(...).collect()` scalings and `clone()` plus
`push` variants in the differential, and `break`
out of the brute arm's feasibility walk. No
feature gap found; nothing here needs a ledger
row.

All three arms print the same 3 lines: the three
examples above plus a single wizard and potion,
one wizard with one potion and with three, one
potion through three wizards, equal mana on
equal wizards, a slow wizard second then first
against falling then rising mana (both `120`),
equal mana through uneven wizards, falling and
rising mana on unit wizards, equal mana repeated,
a hundredfold mana jump and drop (both `904`), a
very slow middle wizard, the constraint maxima
`[5000]`/`[5000]` and `[5000,5000]`/`[5000,5000]`,
reversed skill against reversed mana (both
`125`), and an uneven mixed case (flattened:
`110 5 21 1 15 30 24 18 120 120 24 22 22 55 904
904 202 25000000 75000000 125 125 200`); a big
case, `n = 150`, `m = 150`, skill then mana
values in `1..=5` from the LCG (seed 1234567) --
small values so the brute arm's
one-step-at-a-time start search stays feasible
while the pipeline still overlaps heavily --
which answers `big case: checksum 62561` (the
answer is `62561`); and 1000 random cases from
the LCG (seed 3494: `n` in `1..=8` and `m` in
`1..=6` drawn first, then skill and mana values
in `1..=5`, so equal mana, rising and falling
mana, and single-wizard and single-potion cases
are all common) (`1000 random cases: checksum
680476269`). The checksums fold in each answer
as `check = (check * 131 + got) % 1000000007`.
`brew_potions.py` mirrors the ★ arm and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: each potion's start time is
the smallest time the definition allows against
every earlier potion, not just its predecessor --
potion `j` reaches wizard `i` at `start + offset
* mana[j]`, the offset re-summed from the raw
skill entries each time, and that must not be
before wizard `i` finished any earlier potion --
and the answer adds the last potion's run through
every wizard. No prefix array, no gap formula, no
finish-time state, no candidate search. 1000
random cases from the LCG (seed 3494, the same
generation as the harness: `n` in `1..=8`, `m` in
`1..=6`, skill and mana values in `1..=5`).

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | the answer is between the last potion's own run and brewing every potion strictly one at a time |
| P3 | a single wizard takes `skill[0]` times the total mana |
| P4 | a single potion is just its run through the whole chain |
| P5 | scaling every skill by 3 scales the answer by 3 |
| P6 | scaling every mana by 3 scales the answer by 3 |
| P7 | all mana equal to `c`: `(m - 1) * c * max skill` of gaps plus the last run |
| P8 | appending a copy of the last potion adds exactly `mana[m - 1] * max skill` |
| P9 | a slower first wizard never helps |
| P10 | every potion needing one more mana never helps |
| P11 | an extra wizard of skill 1 at the end adds at least `mana[m - 1]` |
| P12 | dropping the last potion saves at least the last wizard's work on it |
| P13 | the last potion's own run is the whole answer exactly when it is the only potion |
| P14 | the arms agree |

All 17,000 checks pass: `1000 cases: checksum
680476269, 17000 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer as in
the harness.

## Benchmarks

The bench runs the ★ arm on 20 random instances
of `n = 400` wizards and `m = 400` potions, skill
then mana values in `1..=5000` from the LCG (seed
3494), folding each answer into the checksum.
Each case runs the full 399 × 400 gap scan at
constraint-scale values, so the scan dominates
generation. Every implementation prints `20
random cases: checksum 172355057`; that sink was
verified identical across the Kara, Rust
(including overflow-checks), C and Python
mirrors, and `bench.sh` checks the compiled Kara
sink against the mirrors before timing.
Generation is inside the timed region for every
implementation; per case it draws 800 values and
then runs ~160,000 gap terms, so generation is
negligible next to the scan. The Go mirror is
written but untested -- no Go toolchain on this
machine.

BENCHTAB

Measured by hand under the build lock (waited 459s behind bugs-c; load about 1.8, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 8 ms, Rust 9 ms (8 ms overflow-checks), C 7 ms, Python 570 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
