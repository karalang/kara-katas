# 2403. Minimum Time to Kill All Monsters

You are given an integer array `power` where `power[i]` is the
power of the `ith` monster. You start with `0` mana points, and
each day you increase your mana points by `gain`, where `gain`
initially is equal to `1`. Each day, after gaining `gain` mana,
you can defeat a monster if your mana points are greater than or
equal to the power of that monster. When you defeat a monster,
your mana points reset to `0` and `gain` increases by `1`.
Return the minimum number of days needed to defeat all the
monsters. (`1 <= power.length <= 17`, `1 <= power[i] <= 10^9`.)

```
power = [3,1,4]    ->  4
power = [1,1,4]    ->  4
power = [1,2,4,9]  ->  6
```

The first kills the `1` on day 1 (gain becomes 2), waits two
days to bank 4 mana for the `4`, then one day at gain 3 for the
`3`. Two observations collapse the problem to a subset DP.
First, waiting past the day a monster becomes affordable never
helps: the extra mana is discarded by the kill, and the gain
does not grow while you wait. So killing monster `i` at gain
`g` always takes exactly `ceil(power[i] / g)` days. Second, at
every decision point the mana is 0 (it just reset) and the gain
is `1 + (monsters already killed)`, so the set of killed
monsters is the whole state:

```
dp[mask] = fewest days to kill exactly the monsters in mask
dp[mask | (1<<i)] = min over i not in mask of
    dp[mask] + ceil(power[i] / (popcount(mask) + 1))
```

Order genuinely matters, and weakest-first is not optimal:
`[1,1,4,5]` ascending costs `1+1+2+2 = 6`, but killing the `5`
before the `4` costs `1+1+2+1 = 5`, because the `4` then fits
in a single day at gain 4. A weak monster is even an asset --
`[100]` alone takes 100 days, but `[100,1]` takes 51, since
the cheap kill raises the gain before the long wait. The answer
needs 64 bits: seventeen `10^9`-power monsters take about
`10^9 * (1 + 1/2 + ... + 1/17)`, over `2^31`.

Each arm is `fn minimum_time(power: Vec[i64]) -> i64` (the
solution arm as `Solution.minimum_time`; the brute arm as
`minimum_time_brute`). The empty array, outside the stated
constraints, returns 0 in all three arms so they agree on it
too.

## Approaches

| file | mechanism |
|---|---|
| `minimum_time.kara` ★ | bottom-up DP over the killed set: `dp[mask]`, gain `popcount(mask) + 1`, relax by killing one more monster at `ceil(power[i] / gain)` days. O(2^n * n) |
| `minimum_time_solution.kara` | the Solution template's arm: the same state reached top-down over the set still alive, memoized recursion with a `-1` unknown sentinel, gain `1 + n - popcount(alive)`. O(2^n * n) |
| `minimum_time_brute.kara` | every kill order, simulated literally day by day (bank the gain, kill when mana reaches the target, reset, gain + 1); no ceiling formula assumed. Exponential, harness keeps n <= 7 |
| `differential.kara` | the three arms against a literal day-by-day oracle that branches on killing any affordable monster or waiting with mana banked, seven more properties |

Probing notes: the idiomatic forms all work as written --
`mask.count_ones()` for the popcount that sets the gain,
`Vec.filled(1 << n, i64.MAX)` for the DP table, a `-1`-filled
memo table, nested `Vec[Vec[i64]]` memo rows for the oracle's
`(alive, mana)` states, `sort()` / `reverse()` on a cloned
array, and subset tests with `mask & (1 << i)`. The one
diagnostic met along the way was `redundant_clone` in the brute
arm: `simulate(power, order.clone())` warns because a bare
parameter borrows, so it passes `order` directly. No language
gap had to be worked around in any arm.

The three arms print the same 3 lines: the examples above plus
a lone weak and a lone stronger monster, a pair of equals, four
ones, the third example shuffled, descending powers, a strong
monster behind a weak one, two weak monsters unlocking a strong
one, three equals, a spread where order matters, five in a row,
two strong behind two weak, a `10^6`-power monster behind a
weak one, and the empty array
(`4 4 6 1 5 3 4 6 4 6 36 14 16 5 7 500001 0`); every array of
1..5 monsters with powers from `{1, 2, 4, 9, 16}` (`big sweep:
3905 combos, 41565 days in all, checksum 800963426`); and 2000
random cases from the LCG (1..7 monsters, powers 1..20) (`2000
random cases: 34175 days in all, checksum 5165846`). Every
checksum folds in the answer via
`(check * 131 + got) % 1000000007`. `minimum_time.py` mirrors
the ★ arm, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
day-by-day oracle. 1500 random cases from the harness recipe.
The oracle assumes neither the ceiling formula nor
kill-as-soon-as-possible: each day it branches on killing any
affordable monster or waiting with the mana banked, so it
searches the banking strategies the DP argues away.

| | property |
|---|---|
| P1 | the three arms equal the day-by-day oracle |
| P2 | bounds: at least n (one kill a day at most), at most the sum of the powers, and `answer * n >= max power` |
| P3 | reversing the array changes nothing |
| P4 | raising the last monster's power by 5 raises the answer by between 0 and 5 |
| P5 | all powers 1 gives exactly n |
| P6 | answer is n exactly when the sorted powers fit the gains 1..n one apiece |
| P7 | the optimum beats both weakest-first and strongest-first orders |
| P8 | the arms agree |

All 16,500 checks pass: `1500 cases: checksum 810614237, 16500
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 random cases from the LCG (12
monsters each, powers 1..1000000), so each case fills a
4096-state table trying up to 12 kills per state. Every
implementation prints `200 random cases: checksum 123116443`.

BENCHTAB

Measured by hand under the build lock (load average about
1.2-1.7 from sibling kata work; mins in parentheses), medians
of 5 runs after a warmup: Kāra 76.8 ms (min 73.1 ms), Rust
38.2 ms (min 36.3 ms; 85.7 ms, min 74.0 ms, with overflow
checks on), C 57.1 ms (min 55.2 ms; its dp table is a fixed
static array where the others allocate a vector per case), and
Python 1991 ms (min 1829 ms). The Go mirror is written but
untested -- no Go toolchain on this machine.
