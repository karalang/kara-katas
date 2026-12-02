# 2672. Number of Adjacent Elements With the Same Color

You are given an integer `n` for an array `colors` of length `n`,
every element 0 (uncoloured) at first, and a 2D integer array `queries`
where `queries[i] = [index_i, color_i]`. For each query, colour
`colors[index_i]` with `color_i`. Return an array `answer` of the
same length as `queries`, where `answer[i]` is the number of indices
`j` with `0 <= j < n - 1` and `colors[j] == colors[j + 1]` and
`colors[j] != 0` after the i-th query.

```
n = 4, queries = [[0,2],[1,2],[3,1],[1,1],[2,1]]  ->  [0,1,1,0,2]
n = 1, queries = [[0,100000]]                     ->  [0]
```

**Constraints:** `1 <= n <= 10^5`; `1 <= queries.length <= 10^5`;
`queries[i].length == 2`; `0 <= index_i <= n - 1`;
`1 <= color_i <= 10^5`.

## Approaches

| file | mechanism |
|---|---|
| `adjacent.kara` ★ | a count of the equal coloured pairs is kept: painting a place first takes away the pairs it made with its two neighbours, then adds the pairs it makes with them in its new colour. O(1) a query |
| `adjacent_links.kara` | a flag for each gap between neighbours says whether the two share a colour; painting a place sets again the flags of the gaps on either side, `for g in [i - 1, i]`, and the count of flags set is kept as they change. O(1) a query |
| `adjacent_naive.kara` | after each query every pair of neighbours looked at afresh, and those coloured alike, not 0, counted. O(n) a query |
| `adjacent_rec.kara` | recursion: a recursion over the queries carries the colours and the count, each step taking away the pairs the place made and adding the ones it makes. Depth: the queries |
| `adjacent_iter.kara` | iterators: each query `map`ped to the change it makes, the place's neighbours `filter`ed to those inside the array and counted with `filter` and `count` before and after the paint; the answers are a `scan` of the changes |
| `adjacent_solution.kara` | LeetCode's Rust template: `i32` and `Vec<Vec<i32>>` in, `Vec<i32>` out, `vec![0; n as usize]`, `let (i, c) = (q[0] as usize, q[1])`, the neighbours checked with `i > 0 && ..` and `i + 1 < n as usize && ..`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four more
(a place painted its own colour again, a pair broken and mended, the two
ends of a short array, and a run joined in the middle), then 2000 random
runs of 1 to 12 queries on 1 to 8 places with colours from 1 to 3, and 3
runs of 2000 queries on 1000 places with colours from 1 to 5, as a total
of the answers and a checksum. `adjacent.py` mirrors the ★ arm and its
output is byte-identical. The mirror was checked against a recount of
every pair after each query, on 5000 random runs, and the two agreed on
all of them.

## Check and fix

The iter arm was first written with Rust's `scan(0, |pairs, d| { *pairs
+= d; Some(*pairs) })`. `check` reports it (E0200: Kāra's `scan`
closure takes the state by value and returns the new state with the
item), and `karac fix` rewrites it in one call to `|pairs, d| { let
pairs = pairs + d; Some((pairs, pairs)) }`. It wrote the closure on one
line, so it was laid out by hand afterwards. `check` flagged none of
the other four Kāra arms, and `karac fix` finds nothing on them.

The template wrote `Vec<Vec<i32>>` and `Vec<i32>`, `vec![0; n as
usize]`, `Vec::with_capacity`, `&&` four times, `struct Solution;`,
and an adapter with `vec![i as i32, c as i32]`, `&` closure patterns
and a `Solution::` call. `check` reports 12 errors and `karac fix`
carries the arm in one call, reporting 20 edits. `vec![0; n as usize]`
becomes `Vec.filled(n, 0)` and `vec![i as i32, c as i32]` the literal
`[i as i32, c as i32]`; `&&` becomes `and`; the generic brackets, the
struct, the closures' `&` and the `::` paths take Kāra's spelling. The
`q[0] as usize` and `n as usize` casts stand as Rust wrote them. A
second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: after each query, every place's colour found afresh as the
colour of the last query to it so far, or 0, and the indices `j` with
`colors[j] == colors[j + 1] != 0` counted. It checks 400 random runs of
1 to 10 queries on arrays of 1 to 6 places with colours from 1 to 3, all
drawn before any arm answers.

| | property |
|---|---|
| P1 | the answers are the statement read literally |
| P2 | every colour c renamed 10 + 3c: the same answers |
| P3 | every place i mirrored to n - 1 - i: the same answers |
| P4 | one more place at the end, never painted: the same answers |
| P5 | every query made twice in a row: each answer twice |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 runs, total 609: checksum 764100249, 14400
checks over 6 arms: 0 failures` under every lane in Verification; the
total and checksum of the literal answers were checked against a recount
in Python. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M2 | ★: the left pair never taken away | P1 85, P3 128, P5 123, P6 85 |
| M3 | ★: the right pair never added | P1 142, P3 177, P5 142, P6 142 |
| M4 | ★: the right pair looked for two places off | P1 177, P3 219, P5 177, P6 177 |
| M7 | links: only the gap on the right looked at | P1 133, P3 177, P6 133 |
| M10 | links: the first gap never linked | P1 124, P3 119, P6 124 |
| M11 | links: the gap past the right neighbour looked at | P1 149, P3 180, P6 149 |
| M13 | naive: unpainted pairs counted | P1 252, P4 243, P6 252 |
| M14 | naive: only pairs starting at an even place counted | P1 94, P3 73, P6 94 |
| M16 | naive: a pair of colour 3 counted twice | P1 90, P2 90, P6 90 |
| M17 | rec: the last gap never counted | P1 117, P3 119, P4 117, P6 117 |
| M18 | rec: the old pairs counted after the paint | P1 183, P6 183 |
| M20 | rec: the count not carried on | P1 153, P5 183, P6 153 |
| M22 | iter: only the right neighbour looked at | P1 133, P3 180, P6 133 |
| M23 | iter: the first place never a neighbour | P1 75, P3 116, P6 75 |
| M25 | iter: the count started at 1 | P1 400, P6 400 |
| M28 | solution: the old right pair measured in the new colour | P1 118, P3 150, P6 118 |
| M30 | solution: colours above 2 merged | P1 153, P2 194, P6 153 |

P1 and P6 kill all seventeen, P3 eleven, P5 four, and P2 and P4 two
each. Renaming the colours keeps which places match, so P2 catches only
an edit that looks at a colour's value; P4 only one that reaches past the
end of the array or counts unpainted places.

All thirty-one edits in the table's run were killed, and none crashed or
failed differently under the two backends. Fourteen are not kept. Two
fail with the same counts as a kept edit: the naive arm's first and last
pairs never looked at (M12, as M10; M15, as M17). Six fail alike in
threes, because the same slip fails alike in every arm: an unpainted
place's pairs taken away, in the ★, rec and iter arms (M1, M21, M24, P1
344), and the old pairs never taken away, in the links, rec and iter
arms (M9, M19, M26, P1 129, P5 183). Six fail in ways of their own but
were left over once their arm had its share: the ★ arm's repaint in the
same colour counted again and right pair taken away twice (M5, M6), the
links arm's link broken without counting it (M8), and the template's
left pair added only past the second place, old left pair measured in
the new colour and every query in colour 1 (M27, M29, M31).

M8 was first "unpainted neighbours linked", the `colors[g] != 0\` test
dropped. It survived, and could not have failed: a gap is only looked at
beside the place just painted, which is never 0, so two places that
match there are never both unpainted. It was replaced.

## Verification

Every arm prints the same output as `adjacent.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and
`karac __mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no
error. `karac run` and a `karac build` binary print the same output for
every arm and the differential. `karac check --output=json` reports
nothing on any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.24 to 0.53 s under every lane (compile included where there is one),
except the naive arm under `karac __mir-run`, 1.2 s; the differential
takes 0.50 to 0.97 s.

## Benchmarks

The bench builds 1000000 queries on 200000 places, colours from 1 to 4,
once from its own generator, then makes 20 passes, each drawing 1000 of
the queries again and asking for the answers, and folds the total of
each pass's answers plus the pass, and every 1000th answer, into the
checksum. It uses the ★ arm's kept count of pairs in all five languages.
Every implementation prints `20 passes over 1000000 queries on 200000
places: checksum 945020923`, under both a `KARAC_AUTO_PAR=0` build and
a default one.

BENCHTAB
