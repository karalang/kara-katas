# 3693. Climbing Stairs II

You are climbing a staircase with `n`
steps, numbered `1` to `n`, starting from
the ground, step `0`. You are given a
0-indexed array `costs` of length `n`,
where `costs[j - 1]` is the cost of step
`j`. From step `i` you may jump `1`, `2`
or `3` steps to step `j`; the jump costs
`costs[j - 1] + (j - i)^2`, the landing
step's cost plus the square of the jump
length. Return the minimum total cost to
reach step `n`.

```
n = 4, costs = [1, 2, 3, 4] -> 13
n = 4, costs = [5, 1, 6, 2] -> 11
n = 3, costs = [9, 8, 3] -> 12
```

In the first example the cheapest climb is
`0 -> 1 -> 2 -> 4`, paying `1 + 1`, then
`2 + 1`, then `4 + 4`, for `13`. In the
second, `0 -> 2 -> 4` skips both expensive
steps and pays `(1 + 4) + (2 + 4) = 11`.
In the third the direct 3-jump pays
`3 + 9 = 12`, beating every climb that
lands on the expensive early steps.

This is a public problem; the statement,
examples and constraints here follow the
LeetCode problem. The constraints are
`1 <= n <= 10^5`, `costs.length == n` and
`1 <= costs[i] <= 10^4`. Each arm is
`fn climb_stairs_ii(n: i64, costs: ref
Vec[i64]) -> i64` (the solution arm as
`Solution.climb_stairs_ii`; the brute arm
as `climb_stairs_ii_brute`). The arms also
answer outside the constraints: `n <= 0`
is `0`, only the first `n` entries of a
longer `costs` are read, `n` past the
array length clamps to the length, and
zero landing costs are answered by the
same recurrence.

The landing cost is paid on every step
landed on, including step `n`, and never
for the ground or for steps jumped over,
which is the whole tension: a longer jump
pays a quadratically larger penalty
(`1`, `4`, `9`) but skips the landing
costs in between. Greedy cheapest-next
fails on the second example, where the
first step is the trap. With `dp[j]` the
cheapest total to stand on step `j` and
`dp[0] = 0`, the last jump into `j` has
length `1`, `2` or `3`, so `dp[j] =
costs[j - 1] + min(dp[j - 1] + 1,
dp[j - 2] + 4, dp[j - 3] + 9)`. The
all-unit-jumps climb pays every cost plus
`1` per step, so the answer is at most
`sum(costs) + n <= 1000100000` at the
ceiling, comfortably inside `i64`; at
least `ceil(n / 3)` jumps are made, each
paying at least `1 + 1` on in-constraint
input.

## Approaches

The star arm rolls the three dp values
the recurrence can still read: before step
`j`, `prev1`, `prev2` and `prev3` hold
`dp[j - 1]`, `dp[j - 2]` and `dp[j - 3]`,
with `dp[0] = 0` and the two impossible
predecessors of step `1` seeded at
infinity, so one recurrence with no
boundary cases fills every step and the
rotation `prev1, prev2, prev3 = cur,
prev1, prev2` leaves the answer in
`prev1`. The Solution arm keeps the full
`dp` table, offering only the lookbacks
that stay on the staircase -- the template
shape, and the table a path reconstruction
would read. The brute arm walks the other
direction: `climb_from(i)` recurses
forward over the jumps that stay on the
staircase, each paying its landing cost
and squared length plus the recursion from
where it lands, memoized with a separate
seen table so no sentinel doubles as "not
yet computed". The differential checks all
three against an independent oracle that
runs Dijkstra over the step graph,
repeatedly settling the unsettled step
with the smallest distance by a linear
scan and relaxing its three outgoing
jumps, and against literal enumeration of
every jump sequence on the small random
cases.

| file | mechanism |
|---|---|
| `climb_stairs_ii.kara` ★ | rolling three dp values seeded `0, inf, inf`; `dp[j] = costs[j - 1] + min(prev1 + 1, prev2 + 4, prev3 + 9)`, rotate; `O(n)` time, `O(1)` space |
| `climb_stairs_ii_solution.kara` | the Solution template's arm: full `dp` table, each entry the minimum over the lookbacks that stay on the staircase; `O(n)` time, `O(n)` space |
| `climb_stairs_ii_brute.kara` | top-down recursion forward from the ground over jump lengths `1..3`, memoized with a separate seen table; `O(n)` time, `O(n)` space and recursion depth |
| `differential.kara` | the three arms against an independent oracle (Dijkstra over the step graph with linear-scan selection -- no rolling values, no bottom-up table, no top-down recursion), plus literal path enumeration on the random cases, twenty-six properties in all, the structured harness cases, degenerate and out-of-constraint inputs, the 200 big cases, large inputs at the `10^5` ceiling, and the 1000 random cases |

Idiomatic probing notes. The binary
`min(a, b)` (and `a.min(b)`), `i64.MAX / 4`
as the infinity seed, the rolling rotation
`prev1, prev2, prev3 = cur, prev1, prev2`,
the inclusive range `1..=steps`,
`Vec.filled(steps + 1, ...)` tables
(including `Vec[bool]` for the brute arm's
seen table), recursion carrying `mut ref
Vec` memo tables, `d.pow(2)` for the
squared jump length, `costs.clone()`,
`costs[k..n].to_vec()` and
`costs.iter().map(|x| *x * 3).collect()`
in the differential were all probed with
`karac check` and runs and work as
written. No gaps: the spellings that do
not exist are ones with diagnostics naming
the replacement -- `min` is not variadic
(`min(a, b, c)` is error `E0202`, so the
three-way minimum nests), there is no `**`
operator (its diagnostic names `x.pow(n)`),
`i64::MAX` and `i64.max_value()` name
`i64.MAX`, and the parenthesized tuple
assignment `(a, b, c) = (b, c, d)` is error
`E_ASSIGN_TARGET_NOT_PLACE`, naming the
unparenthesized multi-place form the star
arm uses.

All three arms print the same 3 lines. The
first line is the three examples plus
extras, space-separated: the examples
`[1, 2, 3, 4]`, `[5, 1, 6, 2]` and
`[9, 8, 3]`; the empty staircase; a lone
cheap and a lone ceiling-cost step;
`[1, 1]`; `[100, 1]`, jumping over the
expensive first step; `[100, 100, 1]`, the
direct jump; `[1, 100, 100, 1]`, landing
only on the cheap ends; six `3`'s; ten
`1`'s, where unit jumps win; six ceiling
costs, where 3-jumps win; descending and
ascending staircases; alternating cheap
and expensive steps; `[2, 2, 2]`; zero
costs, below the constraint floor, three
and six of them; alternating `4`'s and
`1`'s; one, two, three and four `7`'s;
a ceiling cost between cheap steps; and a
ceiling first step followed by cheap ones:
`13 11 12 0 2 10001 4 5 10 12 21 20 20018
31 35 17 9 3 6 20 8 11 16 22 12 13`; a big
case of 200 cases of length 200, costs
uniform in `1..10000`, from the LCG (seed
`3693`) (`big case: checksum 550643444`);
and 1000 random cases from the LCG (seed
`3693`, fresh: length uniform in `1..12`,
costs uniform in `1..20`, so 84 are
singletons, 72 have length 12, the uniquely
optimal last jump is 1, 2 and 3 in 259, 371
and 301 cases and tied in 69, 98 are won by
the all-unit-jumps path, 891 answer below
the sum of all costs, and 4 have all costs
equal with length above 1) (`1000 random
cases: checksum 578813598`). Every checksum
folds an answer as `fold(check, answer)`,
where `fold(check, v) = (check * 131 + v) %
1000000007`. `climb_stairs_ii.py` mirrors
the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with any arm:
it runs Dijkstra over the step graph --
distances from the ground, repeatedly
settling the unsettled step with the
smallest distance by a linear scan and
relaxing its three outgoing jumps (edge
costs are nonnegative on every case here,
which is what Dijkstra needs) -- so no
rolling values as in the star arm, no
bottom-up table as in the Solution arm,
and no top-down recursion as in the brute
arm. A second, literal oracle enumerates
every jump sequence with no memoization on
the small random cases. Cases are 1000
random cases from the LCG (seed `3693`, the
same generation as the harness), the 200
big cases, the structured harness cases,
degenerate and out-of-constraint inputs
(`n <= 0`, a longer array than `n`, `n` past
the array length, zero costs, and
length-50/60 staircases of ones, ceiling
costs and alternating steps), and large
deterministic inputs at the `10^5` ceiling
(star against Solution and the analytic
answers, since the brute arm's recursion
depth and the oracle's `O(n^2)` selection
stay out of that one). The checksum folds
each oracle answer as in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the examples |
| P6 | literal path enumeration, no memo, agrees with the star arm |
| P7 | the answer is at least `2 * ceil(n / 3)` |
| P8 | the answer is at most `sum(costs) + n`, the all-unit-jumps path |
| P9 | the answer beats or matches the fixed 2-jump and 3-jump strategies |
| P10 | the last-jump recurrence, read off the prefix answers of the same array |
| P11 | raising one landing cost by 7 raises the answer by between 0 and 7 |
| P12 | tripling every landing cost leaves the answer between itself and three times itself |
| P13 | shifting every landing cost up by 5 adds between `5 * ceil(n / 3)` and `5 * n` |
| P14 | splitting at step `k`, the answer never exceeds the optimal prefix to `k` plus the optimal suffix from `k` |
| P15 | walking the dp table back along attaining jumps reaches the ground with lengths in `1..3` summing to the answer |
| P16 | closed forms at `n = 1`, `2` and `3` |
| P17 | the star arm is deterministic |
| P18 | each generated case is in the valid domain |
| P19 | the answer is at least the cheapest landing cost plus 1, and positive |
| P20 | appending a zero-cost step grows the answer by at most 1 |
| P21 | the structured harness cases, all arms against the oracle |
| P22 | degenerate and out-of-constraint inputs, all arms against the oracle |
| P23 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P24 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P25 | singleton, length-12, uniquely-optimal last jumps of each length, tied last jumps, unit-path optima, answers below the cost sum and all-equal inputs all actually occur among the random cases (84, 72, 259, 371, 301, 69, 98, 891 and 4) |
| P26 | large deterministic inputs at the `10^5` ceiling (all ones answering 200000, all ceiling costs over 99999 steps answering 333629997), star against Solution |

All 19,727 checks pass: `1000 cases:
checksum 578813598, 19727 checks over 3
arms: 0 failures`. The checksum folds each
oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 20 cases
generated in the loop. The LCG seeded
`3693` (`state = (state * 1103515245 +
12345) % 2147483648`, `draw = state /
65536`) continues across cases, and each
case is a staircase of 100000 steps -- the
constraint ceiling -- each landing cost
`1 + draw % 10000` after one LCG step, so
costs span the full `1..10000` range and
the optimum mixes jump lengths to skip
expensive steps. Each case runs the rolling
three-value DP over the generated array;
generation is inside the timed region for
every implementation. The sink folds each
answer as `fold(check, answer)`, where
`fold(check, v) = (check * 131 + v) %
1000000007`. Every implementation prints
`20 cases: checksum 380208194`; that sink
was verified on the Kara bench source
(`karac check` and `karac __mir-run`), the
Rust mirror (`rustc -O`, with and without
overflow checks, the same rolling DP), the
C mirror (`clang -O3`, the same DP over a
static buffer) and the Python mirror. The
Kara bench binary is built and measured by
the coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac
build --release`); the Go mirror is
untested, no Go toolchain. Measured
numbers are added by the coordinator under
the bench lock, replacing the placeholder
below.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.2-1.7, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 15 ms |
| Rust (`rustc -O`) | 16 ms |
| Rust (`rustc -O`, overflow-checks) | 16 ms |
| C (`clang -O3`) | 22 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.53 s |
