# 3387. Maximize Amount After Two Days of Conversions

You start with 1.0 of `initialCurrency`. On day 1, `pairs1[i] =
[start, target]` converts `start` to `target` at `rates1[i]`, and
`target` back to `start` at its inverse, as many times as you like; on
day 2, the same with `pairs2` and `rates2`. Neither day's rates
contradict themselves. Return the most of `initialCurrency` you can
hold at the end of day 2.

```
EUR; day 1 EUR->USD 2.0, USD->JPY 3.0; day 2 JPY->USD 4.0, USD->CHF 5.0, CHF->EUR 6.0  ->  720.00000
NGN; day 1 NGN->EUR 9.0; day 2 NGN->EUR 6.0                                              ->  1.50000
USD; day 1 USD->EUR 1.0; day 2 EUR->JPY 10.0                                             ->  1.00000
```

**Constraints:** `1 <= pairs1.length, pairs2.length <= 10`, currencies
of 1 to 3 capital letters, `1.0 <= rates <= 10.0`, no contradictions or
cycles in either day, the answer at most `5 * 10^10`.

## Approaches

| file | mechanism |
|---|---|
| `amount.kara` ★ | each day's pairs a graph both ways, the reverse at the rate's inverse; with no contradictions, a breadth-first walk from the start finds how much of each currency one unit buys, in a `Map`, on each day, and the answer is the most any currency carries over, `first[c] / second[c]`, or 1. O(n) |
| `amount_relax.kara` | the days as the statement runs them: a purse of what can be held, 1 of the start at first, every pair tried both ways again and again, raising an amount whenever a conversion gives more, until a round changes nothing; the second day starts from the first day's purse. O(n^2) |
| `amount_closure.kara` | every currency numbered through a `SortedMap`, each day's rates in a matrix closed under chaining by Floyd and Warshall's three loops; the best over every currency of the first day's rate to it times the second day's back. O(n^3) |
| `amount_unions.kara` | each day a union-find with weights, a `struct` with `find` and `join`: every currency knows its root and how much of itself one unit of its parent buys, paths compressed by recursion; two currencies in one set convert at the ratio of their weights. O(n log n) |
| `amount_solution.kara` | a Rust solution as LeetCode's Rust users write it: `build` and `dfs` nested in the method, a `HashMap<String, Vec<(String, f64)>>` through `entry(..).or_default()`, `dfs` recursing over a `&str` with a `&mut HashMap<String, f64>`, and the answer from `1.0f64` with `ans.max(a / b)`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and three
more (a start in no pair, a currency reached two ways, and the second
day undoing the first), on one line, each to five places; then 10 pairs
a day, the constraints' most, over 11 or 12 currencies, three pairs of
days drawn at random, on one line; then 2000 random pairs of days over
the first 2 to 6 currencies, each day a forest of 1 to one less than
that many pairs, folded into a sum and a checksum of the answers in
thousandths. The random rates are 1, 2, 4 or 8, so that every arm's
products and quotients are exact and print alike. `amount.py` mirrors
the ★ arm, and its output is byte-identical.

```
[720.00000, 1.50000, 1.00000, 1.00000, 7.50000, 1.00000]
[8.00000, 32.00000, 1.00000]
2000 random days: sum 19683000, checksum 848688517
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every run of conversions on the first day, each pair
taken either way, of up to as many steps as the day has pairs, from 1
of the start; the most of each currency so held; then every run on the
second day from each of those, and the most of the start at the end of
any. It draws 2000 random pairs of days over the first 2 to 5
currencies, each day a forest of 1 to one less than that many pairs at
rates from 1.0 to 10.0 in steps of 0.5, all before any arm answers.
Answers are compared to within a relative `10^-9`.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | at least 1 |
| P3 | each day's pairs listed in reverse, each turned around at the inverse rate: the same answer |
| P4 | every currency renamed, an X added to its name: the same answer |
| P5 | the first day's pairs and rates on the second day too: 1 |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 pairs of days, sum 28336549: checksum 635880123, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same days, the same runs in the same order, gives
the same sum and checksum. On a failure it prints the first ten and
then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the reverse edge at the rate itself, not its inverse | P1 858, P3 1257, P6 858 |
| M2 | ★: the second day's walk read the wrong way round | P1 1001, P5 955, P6 1001 |
| M3 | relax: the second day started from a fresh purse | P1 704, P6 704 |
| M4 | relax: a pair taken only forward | P1 426, P3 287, P6 426 |
| M5 | closure: the chaining loop with the go-between innermost | P1 23, P3 34, P6 23 |
| M6 | closure: the second day's rate read from the start, not back to it | P1 1001, P5 955, P6 1001 |
| M7 | unions: a join hanging the root at the plain rate | P1 313, P3 417, P6 313 |
| M8 | unions: the start's own weight left out | P1 961, P3 1328, P5 919, P6 961 |
| M9 | solution: the walk's value not carried along an edge | P1 332, P6 332 |
| M10 | solution: the second day's walk started from 2 | P1 704, P6 704 |

## Benchmarks

The bench runs the ★ arm on 100 pairs of days of 10 pairs each, the
constraints' most, over 12 currencies, rates from 1.0 to 2.0 in steps
of 0.25, drawn once; then 450000 rounds, the r-th setting one first-day
rate anew and asking again, in all five languages. Every implementation
prints `450000 rounds over 100 pairs of days: sum 2019104665, checksum
425566197`. Kāra and Rust take the day's names by value, as LeetCode's
signature does, so each round clones them, and walk with a hash map
keyed by the names; Go and Python pass the names shared and walk with
their own maps. C numbers the names once per day in a hash table of its
own, open addressing, and walks arrays by number, so it hashes each
name far less often than the others.

BENCHTAB

## Verification

All five arms print the same output as `amount.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

Two arms of my own checked clean as written: a `Map[String, Vec[(String,
f64)]]` filled through `entry(pair[0].clone()).or_insert(Vec.new())
.push(..)`, `while let Some(at) = queue.pop_front()` on a `VecDeque`,
`amount[to.clone()] = here * rate`, `best.max(bought / back)` over a
`Map` walk, a `struct` whose `find(mut ref self, ..)` recurses with
`let Some((up, w)) = self.parent.get(x).cloned() else { .. };`, and
`pairs1.iter().flat_map(|p| p.iter())`. The relaxation arm was written
with Rust's `for (from, to, by) in [(a.clone(), b.clone(), rate), (b, a,
1.0 / rate)]`, which in Rust takes the array by value; Kāra's bare `for`
borrows it, so `purse[to] = got` drew E0516, moving a `String` out of a
borrowed place, with no machine fix. Following its help, the loop was
written over `[..].into_iter()` by hand. The span names `purse`, not
`to`; that and the missing fix are noted for review. The closure arm,
written `pairs1.iter().flatten()` as in Rust, drew E0200, `flatten`
needing items that are themselves iterators and a `Vec` not being one;
one `karac fix` run reported 2 fixes, writing `.flat_map(|v| v.iter())`
for both days. Its `index[name.clone()] = index.len()` on a
`SortedMap`, `rate[i][j].max(..)` on an `f64` and `fold(1.0, |a, b|
a.max(b))` passed as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 77 fixes; a second run found nothing left. The two `fn`s nested
in the method were moved out to the top level, `&Vec<Vec<String>>`
becoming `ref Vec[Vec[String]]`, `&HashMap<..>` `ref Map[..]`, `&mut
HashMap<String, f64>` `mut ref Map[String, f64]` and `u: &str` `u:
Str`; `struct Solution {}` was added and `use
std::collections::HashMap;` dropped; every `HashMap` became `Map` and
`HashMap::new()` `Map.new()`; `or_default()` became `or_insert(Vec.new())`;
`(p, &r)` lost its `&`; `!seen.contains_key(v)` became `not
seen.contains_key(v)`; the calls' `&` and `&mut` became nothing and
`mut`; `1.0f64` became `1.0`; `for (c, &a)` lost its `&` and `if let
Some(&b) = d2.get(c)` became `if let Some(b) = d2.get(c).cloned()`; and
in the glue `Solution::` became `Solution.`. `seen.insert(u.to_string(),
val)`, the recursive `dfs(g, v, val * r, ..)` over a `ref String` where
`Str` is asked, and `ans.max(a / b)` passed as written.
