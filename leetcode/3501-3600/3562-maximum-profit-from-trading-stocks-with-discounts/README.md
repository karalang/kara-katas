# 3562. Maximum Profit from Trading Stocks with Discounts

There are `n` employees, numbered
1 to `n`, with employee 1 the CEO.
`present` and `future` give, in
employee order, the price at which
each employee can buy a stock today
and the price they can sell it for
tomorrow. `hierarchy` lists pairs
`[u, v]` meaning `u` is the direct
boss of `v`, forming a tree rooted
at the CEO. Given a `budget`, choose
which employees buy (each at most
once, paid for only from the budget,
never from future profits) to
maximise the total profit
`future - paid`, where an employee
whose direct boss also buys pays
only `floor(present / 2)`. Return
the maximum profit without exceeding
the budget.

```
n = 2, present = [1,2], future = [4,3],
    hierarchy = [[1,2]], budget = 3 -> 5
n = 2, present = [3,4], future = [5,8],
    hierarchy = [[1,2]], budget = 4 -> 4
n = 3, present = [4,6,8], future = [7,9,11],
    hierarchy = [[1,2],[1,3]], budget = 10 -> 10
n = 3, present = [5,2,3], future = [8,5,6],
    hierarchy = [[1,2],[2,3]], budget = 7 -> 12
```

In the first example both buy: the
CEO pays 1 for a profit of 3, and
the discount makes employee 2 pay
`floor(2 / 2) = 1` for a profit of
2, spending 2 of the budget of 3.
In the second both together would
cost `3 + 2 = 5 > 4`, so employee 2
alone at full price (profit 4) is
best. In the third the CEO and
employee 3 buy for `4 + 4 = 8`,
profit `3 + 7 = 10`. In the fourth
the discounts cascade down the
chain: costs `5 + 1 + 1 = 7`,
profits `3 + 4 + 5 = 12`.

**Constraints:** `1 <= n <= 160`,
`present.length == future.length ==
n`, `1 <= present[i], future[i] <=
50`, `hierarchy.length == n - 1`
with pairs `[u, v]`, `1 <= u, v <=
n`, `u != v`, no duplicate edges, no
cycles, employee 1 the direct or
indirect boss of everyone, and
`1 <= budget <= 160`. Each arm is
`fn max_profit(n: i64, present: ref
Vec[i64], future: ref Vec[i64],
hierarchy: ref Vec[Vec[i64]],
budget: i64) -> i64` (the solution
arm as `Solution.max_profit`; the
brute arm as `max_profit_brute`),
keeping LeetCode's own method name
(`maxProfit`) for the question; the
arrays are in employee order, so
employee `i` is at index `i - 1`,
while `hierarchy` keeps its 1-based
ids. The profit is at most
`160 * 50 = 8000`, comfortably an
`i64`, and never negative, since
buying nobody is always allowed.

## Approaches

Only one thing about the ancestors
matters to an employee: whether
their direct boss bought, because
that alone decides their price --
full `present`, or
`floor(present / 2)` (which is 0
when `present` is 1). So each
subtree can be summarised by two
budget profiles, one per boss
decision, where profile `p[b]` is
the most profit in the subtree
spending at most `b`. The children
of an employee are independent
given that employee's own decision,
so they combine as knapsack items:
from their full-price profiles if
the employee skips, from their
discounted profiles if the employee
buys. Buying at a loss is sometimes
right, purely to discount the next
level, and a grandparent's purchase
does nothing for a grandchild whose
own boss skipped. The CEO has no
boss, so the answer is the CEO's
full-price profile at the budget.
The arms differ in how they use
this: returned profiles from a
recursion, a flat postorder table,
and no use of it at all.

| file | mechanism |
|---|---|
| `max_profit.kara` ★ | recursive tree DP: the DFS returns a `(Vec[i64], Vec[i64])` pair of budget profiles (boss skipped / boss bought) per employee, children knapsack-merged twice -- from their full-price profiles for the skip row, from their discounted profiles for the buy row -- and each profile the better of skipping and buying at its boss-dependent cost; O(n * budget^2), recursion depth the tree height |
| `max_profit_solution.kara` | the Solution template's arm: an iterative postorder DP table, employees listed boss-first with the order list doubling as the queue and one flat `Vec` indexed by `((u * 2) + p) * (budget + 1) + b`, children merged into a flat pair of rows read straight from the table; no recursion, no returned profiles, O(n * budget^2) time and O(n * budget) space |
| `max_profit_brute.kara` | the statement literally: every subset of employees is enumerated as a bitmask, a member paying `floor(present[i] / 2)` exactly when its direct boss is also in the subset and the full price otherwise, counting only subsets whose total cost fits the budget; O(n * 2^n), so the harness keeps its trees small |
| `differential.kara` | the three arms against an independent oracle (a boss-first decision recursion over position, budget left and a bought-bitmask, spending the budget down as it decides), fourteen more properties, the structured cases, and an exhaustive two-employee sweep |

Idiomatic probing notes. Everything
probed worked as written, and no
feature gap was found: a
`(Vec[i64], Vec[i64])` tuple return
for the star arm's profile pair and
a five-tuple `(i64, Vec[i64],
Vec[i64], Vec[Vec[i64]], i64)` for
the harness's random cases, both
destructured at the call site;
adjacency as `Vec[Vec[i64]]` from
`Vec.filled(n, [])` with independent
rows; `best.max(...)` for the
running knapsack maximum; the order
list doubling as a boss-first queue
via a head index; bitmask subset
enumeration with `(mask >> i) & 1`
and `1 << n`; `.clone()` on a
`Vec[i64]` and on a
`Vec[Vec[i64]]` for the
differential's transformed cases;
an underscore-prefixed unused
binding for the CEO's discounted
profile; and the harness's
`shown.iter().map(|x|
f"{*x}").collect()`. Also probed
working, though the differential
names its example arrays instead so
each can be reused across the arms:
array literals passed directly where
a `ref Vec[i64]` or
`ref Vec[Vec[i64]]` is expected. No
silent workarounds were needed:
every construct in the arms is the
natural spelling probed above. One
limitation is the star arm's own,
not the language's: its recursion
depth is the tree height, so a
160-employee chain is the Solution
arm's job.

All three arms print the same 3
lines: the four examples above plus
a single employee who profits (4),
one who would lose (buy nobody, 0)
and one who is unaffordable (0); a
chain `[1, 1] -> [1, 10]` on a
budget of 1, where the boss buying
for 1 discounts the child to
`floor(1 / 2) = 0` (10); a
loss-making boss worth buying to
unlock a discount (`[10, 20] ->
[1, 30]`, budget 20, profit 11); a
chain where only the direct boss
discounts, so the grandchild pays
full price (8); siblings competing
for the budget under a boss who
never buys (9); an exactly spent
budget (9); a discount turning a
losing stock profitable (3); a chain
of odd prices cascading floor
discounts (16); a boss discounting
three children at once (19); nobody
worth buying even on a budget of
100 (0); the cheapest stock at the
highest future price (49); and an
unaffordable boss whose subtree
still trades (7), in order:
`5 4 10 12 4 0 0 10 11 8 9 9 3 16 19
0 49 7`; a big case (one tree on
`n = 15` employees from the LCG,
seed `1234567`, each employee
`i >= 2` drawing a boss in `1..i`,
present in `1..=20` and future in
`1..=25`, sweeping the budget over
1, 5, 10, 15, 20, 30, 40, 60, 90
and 160 so it goes from almost
nothing to more than every stock
together costs; `n = 15` keeps the
brute arm's `2^15` subsets per
budget feasible) (`big case:
checksum 926085556`); and 1000
random cases from the LCG (seed
`3562`: `n` in `1..=9`, each
employee `i >= 2` drawing a boss in
`1..i`, present in `1..=12`, future
in `1..=16`, budget in `1..=24`, so
the brute arm's subset enumeration
stays feasible on the identical
generation) (`1000 random cases:
checksum 757831482`). Every
checksum folds as `check = (check *
131 + got % 1000000007 + 1) %
1000000007`. `max_profit.py` mirrors
the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle that decides employee by
employee in boss-first order: a
recursion over (position in that
order, budget left, bitmask of who
has bought) skips the next employee
or buys them -- at half price,
floored, exactly when their direct
boss's bit is already set, which
boss-first order guarantees is
decided -- spending the budget down
as it goes and never taking a
purchase that does not fit. No
subtree profiles or knapsack merging
(the star arm), no postorder table
(the Solution arm), no scoring of
complete subsets after the fact (the
brute arm). 1000 random cases from
the LCG (seed `3562`, the same
generation as the harness), plus the
structured harness cases and an
exhaustive sweep of every
two-employee case with present and
future in `1..=4` and budget in
`1..=8`, each checked against the
oracle on all three arms.

| | property |
|---|---|
| P1 | the three arms equal the oracle |
| P2 | the answer is non-negative and at most the sum of the positive `future - floor(present / 2)` amounts |
| P3 | a budget one larger never lowers the answer, one smaller never raises it |
| P4 | a budget of 0 answers 0 (the CEO pays at least 1, so no discount chain can start) |
| P5 | the four examples, on every arm |
| P6 | a single employee earns `future - present` when positive and affordable, else 0, on every arm |
| P7 | reversing the order of the hierarchy edges changes nothing |
| P8 | an extra never-worth-buying employee under the CEO (present 50, future 1, no reports) changes nothing |
| P9 | the arms agree with each other |
| P10 | the answer is at least the best single purchase at full price, or 0 |
| P11 | raising the CEO's future price by 5 raises the answer by between 0 and 5 |
| P12 | raising the CEO's present price by 1 never raises the answer |
| P13 | each generated case is in the valid domain: `n` in `1..=9`, present in `1..=12`, future in `1..=16`, budget in `1..=24`, `n - 1` edges from a smaller-numbered boss |
| P14 | the same prices and budget on a chain hierarchy and on a star hierarchy also match the oracle |
| P15 | the structured harness cases and every two-employee case with present/future in `1..=4`, budget in `1..=8`, all arms against the oracle |

All 40,198 checks pass: `1000
cases: checksum 757831482, 40198
checks over 3 arms: 0 failures`.
The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 48 cases
at `n = 160`, the constraint
maximum, with `budget = 80`,
generated in the loop from the LCG
(seed `3562`): each employee
`i >= 2` draws a boss in `1..i` (a
random recursive tree), then present
and future are drawn in `1..=50`, so
every case is a full-size tree DP --
159 edges each merging budget
profiles of length 81 twice, roughly
a million merge steps per case.
Generation is inside the timed
region for every implementation.
Every implementation prints `48
cases: checksum 654250432`; that
sink was verified on the Kara bench
source (via `karac __mir-run`), the
Rust mirror (`rustc -O`), the C
mirror (`clang -O3`) and the Python
mirror, and `bench.sh` checks the
compiled Kara sink against the Rust,
C and Go mirrors before timing. The
workload is sized so the compiled
mirrors run in the low hundreds of
milliseconds.

BENCHTAB

Measured by hand under the build lock (load about 1.1-1.3, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 68 ms, Rust 78 ms (69 ms overflow-checks), C 82 ms, Python 5520 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
