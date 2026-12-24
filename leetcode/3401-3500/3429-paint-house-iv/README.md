# 3429. Paint House IV

Given an even number `n` of houses in a row and a
`cost` table of size `n x 3`, where `cost[i][j]` is
the cost of painting house `i` colour `j + 1`,
return the minimum total cost of a painting in
which no two adjacent houses share a colour and
houses equidistant from the ends -- `i` and
`n - 1 - i` -- also differ.

```
n = 4, cost = [[3,5,7],[6,2,9],[4,8,1],[7,3,5]]                 ->  9
n = 6, cost = [[2,4,6],[5,3,8],[7,1,9],[4,6,2],[3,5,7],[8,2,4]] -> 18
```

In the first example the optimal painting is
colours `[1,2,3,2]` at costs `[3,2,1,3]`; in the
second `[1,3,2,3,1,2]` at costs `[2,8,1,2,3,2]`.
The equidistant condition is what separates this
from Paint House I: it couples the two halves of
the row, so a left-to-right scan over single
houses cannot decide house `i` without knowing
house `n - 1 - i`. The fix is to move inward pair
by pair: an equidistant pair is one of the 6
ordered colour pairs with different colours, and
consecutive pairs interact only through the two
adjacencies on their own sides (plus, for the
innermost pair, the centre adjacency, which is
the pair's own two colours differing).

**Constraints:** `2 <= n <= 10^5`, `n` even;
`cost.length == n`; `cost[i].length == 3`;
`0 <= cost[i][j] <= 10^5`. Each arm is
`fn min_cost(n: i64, cost: Vec[Vec[i64]]) -> i64`
(the solution arm as `Solution.min_cost`; the
brute arm as `min_cost_brute`). The arms also
handle inputs beyond the constraints, under one
defined extension: `n = 0` answers 0, `n = 1` the
cheapest colour, odd `n > 1` paints the middle
house the one colour different from both
innermost colours (it is equidistant only from
itself, so only its two adjacencies constrain
it), and negative costs work unchanged -- no arm
uses a sentinel infinity, so nothing assumes
nonnegative costs. Under the constraints the
answer is at most `10^5 * 10^5 = 10^10`, well
inside i64.

The three arms are three ways of searching the
same colourings: roll a 6-state DP inward over
the pairs, recurse inward over the pairs with a
memo table, or enumerate every colouring of the
whole row and check both conditions literally.

## Approaches

| file | mechanism |
|---|---|
| `paint_house_iv.kara` ★ | DP over pairs: the state is one of the 6 ordered colour pairs `(left, right)`, `left != right`, held as parallel `Array[i64, 6]` tables; `dp[s]` is the cheapest cost for the pairs so far ending in state `s`, and a transition to the next pair inward requires both colours to differ from the previous pair's colours on their own side. The best predecessor is folded as an `Option` (every state has a valid predecessor -- its own swap -- so the `unwrap` always succeeds) instead of a sentinel infinity. O(n) time, O(1) extra space |
| `paint_house_iv_solution.kara` | the Solution template's arm: top-down recursion `dfs(i, prev_left, prev_right)` over pairs inward, previous colour 3 meaning "no previous pair", with a flat `Vec[Option[i64]]` memo indexed by `(i * 4 + prev_left) * 4 + prev_right`. O(n) states and time, O(n) memo space; recursion depth `n / 2` (50000 at the constraint maximum, where the star arm is the one to use) |
| `paint_house_iv_brute.kara` | the definition literally: every counter `code` in `0..3^n` is decoded in base 3 (digit `i` is house `i`'s colour), checked against adjacency and the equidistant condition, and the cheapest surviving total wins. No pair structure is used. O(3^n * n) time, O(n) space, so only small `n` |
| `differential.kara` | the three arms against a half-split oracle (the two halves enumerated independently and combined only when the cross conditions hold), eleven more properties, and fixed example / empty / single / odd / tie / negative / maximum-cost cases |

Idiomatic probing notes. The fixed-size state
tables are the natural place for an array type,
and the Rust spelling is rejected with a helpful
diagnostic (probed): `let left: [i64; 6] = [...]`
is ``error[E0001]: `[T; N]` is Rust's array type
-- in Kāra a fixed-size array is `Array[T, N]` ``.
The Kāra spelling `Array[i64, 6]` checks, indexes,
assigns elementwise, reports `.len()`, and copies
whole (`dp = next`), which is what the star arm
uses. A `Vec[(i64, i64)]` of the 6 pairs with
`for (a, b) in pairs` destructuring also checks
and runs (probed); the parallel arrays were kept
because the transition test reads `left[p]`,
`right[p]` by state index anyway. Iterator
minimums return an `Option`: `dp.iter().min()` on
a `Vec[i64]` prints `Some(1)` (probed), as does
`(0..6).map(|i| i * i).min()`; the arms fold their
minimums as `Option` values by hand where the
candidate set is filtered (valid predecessors,
valid colourings), and `best.unwrap()` checks and
runs (probed). No compiler gap was hit: every
natural spelling either worked or was redirected
by its diagnostic to the spelling used, with no
workaround. `karac fmt --check` would collapse
the harness's shown-case list onto one line and
join the star arm's wrapped `next[q]` assignment,
exactly as it would for the neighbouring katas;
they stay in the pattern's shape.

All three arms print the same 3 lines: the
examples above plus `n = 0`, a single house,
`[[1,100,100],[100,1,100]]`, all-zero costs, the
same colour cheapest everywhere
(`[[1,9,9]] x 4 -> 20`, where both conditions
bind), a rotating cheapest colour, negative
costs, constraint-maximum costs, all-tied costs,
the odd extension `[[1,2,3]] x 3 -> 6`, and two
patterned tables
(`9 18 0 1 2 0 20 12 -10 200000 8 6 9 4`); a big
case, `n = 12` with `cost[i][j] = ((7i + 13j) %
17) + 1`, sized so the brute arm's
`3^12 = 531441` colourings stay feasible
(`big case: 52`); and 2000 random cases from the
LCG (`n` even in 2..8, small enough for the brute
arm, costs in 0..100000, the constraint box for
the costs) (`2000 random cases: checksum
935781678`). The checksum folds each answer in as
`check = (check * 131 + got) % 1000000007`;
answers are nonnegative on the random cases, so
no range fix-up is needed. `paint_house_iv.py`
mirrors the ★ arm (the 6 pairs as a list of
tuples, each DP layer a comprehension taking the
minimum over valid predecessors) and its output
is byte-identical. All three arms and the
differential also produce identical output under
`karac run` and a `KARAC_AUTO_PAR=0 karac build
--release` binary.

## Differential

`differential.kara` holds copies of the three
arms and a half-split oracle: every colouring of
the left half (houses `0..m`) and every colouring
of the right half (houses `m..n`, which holds the
middle house when `n` is odd) is decoded from a
base-3 counter, each half is checked for its own
internal adjacencies, and a pair of halves is
combined only when the cross conditions hold --
equidistant houses differ, and the centre
neighbours `m - 1` and `m` differ. No arm
searches this way: the star and solution arms
move pair by pair inward, and the brute
enumerates whole-row colourings in one counter.
1000 random cases from the LCG (`n` in 0..8 of
either parity, so the empty, single and odd
extensions occur, costs in -3..6 so ties and
negative costs are frequent), plus fixed example,
empty, single, odd, tie, negative and
maximum-cost cases on all three arms and the
oracle before the loop.

| | property |
|---|---|
| P1 | the three arms equal the half-split oracle |
| P2 | per-house bounds: between the sum of cheapest colours and the sum of dearest |
| P3 | reversing the row changes nothing |
| P4 | permuting the colours changes nothing |
| P5 | scaling all costs by 3 scales the answer by 3 |
| P6 | adding 7 to every entry adds `7n` |
| P7 | constant costs answer `n` times the constant (0 and 5) |
| P8 | raising one entry by 10 raises the answer by 0..10 |
| P9 | the adjacent-only relaxation (Paint House I) lower-bounds the answer |
| P10 | the equidistant-only relaxation (pairs optimised independently) lower-bounds the answer |
| P11 | closed forms: one house its cheapest colour, two houses the cheapest ordered pair of different colours |
| P12 | the arms agree |

All 17,032 checks pass: `1000 cases: checksum
873704666, 17032 checks over 3 arms: 0 failures`.
The checksum folds each answer in with a +100000
offset, since answers can be negative on these
signed cases.

## Benchmarks

The bench runs the ★ arm on 50 cost tables from
the LCG, each `n = 10000` houses by 3 colours
with costs in 0..100000 -- inside the constraint
box -- folding each answer into the checksum.
Every implementation prints `50 queries: checksum
307806114`; that sink was verified identical
across the Kara, Rust, C and Python mirrors.
Generation is inside the timed region for every
implementation, and it is most of the work: the
DP itself is 5000 pair steps of 36 transition
tests per query. The C mirror holds the table as
one flat array where the Kara arm's signature is
a `Vec` of row `Vec`s (the Rust and Go mirrors
keep the nested rows), so part of the C gap is
representation, not the DP.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load
average about 2.5-2.7 with sibling katas running,
so the medians are soft and individual runs were
bimodal), one warmup run then medians of 5 runs
(Python median of 3): Kara 63 ms, Rust 99 ms,
C 41 ms, Python 3.97 s. The Go mirror is written
but untested -- no Go toolchain on this machine.
