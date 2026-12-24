# 2431. Maximize Total Tastiness of Purchased Fruits

You are given two non-negative integer arrays `price` and
`tastiness`, both of length `n`, and two non-negative integers
`maxAmount` and `maxCoupons`. `price[i]` is the price of the
`i`th fruit and `tastiness[i]` its tastiness. Purchase some
fruits so the total tastiness is maximized and the total price
does not exceed `maxAmount`. A coupon buys a fruit for half
its price, rounded down; at most `maxCoupons` coupons may be
used. Each fruit can be purchased at most once, and a coupon
can be used on a fruit at most once -- so each fruit has
exactly three fates: skipped, bought at `price[i]`, or bought
with one coupon at `price[i] / 2` rounded down. Return the
maximum total tastiness. Constraints: `1 <= n <= 100`,
`0 <= price[i], tastiness[i], maxAmount <= 1000`,
`0 <= maxCoupons <= 5`. Note the zeros: a fruit can be free,
worthless, or priced 1 so a coupon makes it free.

```
price = [10,20,20], tastiness = [5,8,8], maxAmount = 20, maxCoupons = 1  ->  13
price = [10,15,7],  tastiness = [5,8,20], maxAmount = 10, maxCoupons = 2  ->  28
```

In the first, buy the first fruit at full price (10) and the
second with the coupon (20 / 2 = 10): 20 spent, tastiness
5 + 8 = 13, and the third fruit no longer fits. In the
second, spend both coupons on the last two fruits: 15 / 2
rounds down to 7 and 7 / 2 to 3, exactly the budget of 10,
for 8 + 20 = 28.

This is a 0/1 knapsack with a second capacity. Let
`dp[a][c]` be the most tastiness buyable spending at most
`a` with at most `c` coupons over the fruits considered so
far. Each fruit either leaves the cell alone, fills it from
`dp[a - price[i]][c]`, or fills it from
`dp[a - price[i] / 2][c - 1]`, adding `tastiness[i]` in the
buying cases. Running both `a` and `c` downwards makes one
table enough: every source cell still holds its value from
before this fruit. That stays true at price 0 or 1, where the
coupon price is 0 -- the coupon source is then `dp[a][c - 1]`,
untouched because `c` descends, and the full-price source at
price 0 is the cell itself, read before it is written -- so a
free fruit is still bought only once.

Each arm is
`fn max_tastiness(price: Vec[i64], tastiness: Vec[i64], max_amount: i64, max_coupons: i64) -> i64`
(the solution arm as `Solution.max_tastiness`; the brute arm
as `max_tastiness_brute`). The empty basket, outside the
stated constraints, returns 0 in all three arms so they agree
on it too.

## Approaches

| file | mechanism |
|---|---|
| `max_tastiness.kara` ★ | in-place budget-by-coupons knapsack: one flat table, both loops descending, skip / full price / coupon per fruit. O(n * max_amount * max_coupons) |
| `max_tastiness_solution.kara` | the Solution template's arm: top-down recursion over (fruit, money left, coupons left) with a flat memo, -1 until known; only reached states are computed |
| `max_tastiness_brute.kara` | enumerate every assignment of the three fates as a base-3 code and total cost, coupons and tastiness literally. O(n * 3^n), harness keeps n <= 7 |
| `differential.kara` | the three arms against a subset-and-savings oracle (a subset is priced at full price minus its largest coupon savings), seven more properties |

Probing notes: the idiomatic forms all work as written --
the flat table as `Vec.filled((max_amount + 1) * width, 0)`
indexed `a * width + c`, descending ranges
`(half..max_amount + 1).rev()` and `(0..max_coupons + 1).rev()`,
`best.max(...)` on `i64`, a random case returned and
destructured as a four-tuple
`(Vec[i64], Vec[i64], i64, i64)`, the memo passed as
`mut ref Vec[i64]` through the recursion, `clone()` then
`push` / `reverse()` for the append and order properties, and
`savings.sort()` then `reverse()` in the oracle. The flat
table is a choice (one allocation, index arithmetic by hand)
rather than a workaround. No language gap had to be worked
around in any arm.

The three arms print the same 3 lines: the examples above
plus a single fruit at full price, the same fruit only
affordable with a coupon, and unaffordable even then; a free
fruit and two free fruits at budget 0; two price-1 fruits
with one coupon and with two; an odd price halved; a coupon
saved for the expensive fruit; a no-coupon knapsack choice;
more coupons than fruits; a worthless free fruit beside a
priced one; the empty basket; and a maximum-price fruit
halved to the budget
(`13 28 7 7 0 9 13 10 16 10 53 9 11 3 0 1000`); every basket
of 0..4 fruits over six kinds (price 0, 1 or 4 by tastiness 2
or 5) at budgets 0, 2, 4 and 7 with 0, 1 and 3 coupons
(`big sweep: 18660 combos, 193031 tastiness in all, checksum
92454619`); and 2000 random cases from the LCG (1..7 fruits,
prices 0..12, tastiness 0..15, budget 0..25, coupons 0..4, so
free fruits and binding budgets are common) (`2000 random
cases: 43374 tastiness in all, checksum 932594236`). Every
checksum folds in the answer via
`(check * 131 + got) % 1000000007`.
`max_tastiness.py` mirrors the ★ arm, and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
subset-and-savings oracle. 1500 random cases from the harness
recipe.

| | property |
|---|---|
| P1 | the three arms equal the subset-and-savings oracle |
| P2 | bounds: between 0 and the tastiness of every fruit together |
| P3 | a bigger budget never hurts |
| P4 | one more coupon never hurts |
| P5 | appending a free fruit of tastiness 7 adds exactly 7 |
| P6 | appending a fruit no coupon can make affordable changes nothing |
| P7 | reversing the fruit order changes nothing |
| P8 | tripling every tastiness triples the answer |

All 15,000 checks pass: `1500 cases: checksum 507194995,
15000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100 random cases from the LCG
(40 fruits each, price and tastiness 1..30, budget 150,
5 coupons). Every implementation prints `100 random cases:
checksum 426016408`.

BENCHTAB

Measured by hand under the build lock (load average about
6.1 / 3.7 / 2.4 from sibling kata work; mins in parentheses),
medians of 15 runs after warmup: Kāra 8.2 ms (min 7.9 ms),
Rust 8.0 ms (min 7.5 ms; 7.7 ms with overflow checks on),
C 5.4 ms (min 4.8 ms; its arrays are fixed stack buffers
where the others allocate vectors per case), and Python
1743 ms (min 1520 ms, median of 5 after warmup). Generation
is inside the timed region for every implementation. The Go
mirror is written but untested -- no Go toolchain on this
machine.
