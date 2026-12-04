# 1475. Final Prices With a Special Discount in a Shop

You are given an integer array `prices` where `prices[i]` is the price
of the `i`th item in a shop.

There is a special discount for items in the shop. If you buy the `i`th
item, then you will receive a discount equivalent to `prices[j]` where
`j` is the minimum index such that `j > i` and `prices[j] <= prices[i]`.
Otherwise, you will not receive any discount at all.

Return an integer array `answer` where `answer[i]` is the final price
you will pay for the `i`th item of the shop, considering the special
discount.

```
prices = [8,4,6,2,3]   ->  [4,2,4,2,3]
prices = [1,2,3,4,5]   ->  [1,2,3,4,5]
prices = [10,1,1,6]    ->  [9,0,1,6]
```

**Constraints:** `1 <= prices.length <= 500` and `1 <= prices[i] <=
1000`.

The arms are `fn final_prices(prices: Vec[i32]) -> Vec[i32]`.

## Approaches

| file | mechanism |
|---|---|
| `final_prices.kara` ★ | a stack of the places still waiting for their discount, their prices rising from the bottom: each price takes its discount off every waiting place whose price it is at most, and those leave the stack. O(n) |
| `final_prices_scan.kara` | the statement as written: for each item, the prices after it scanned for the first one at most its own. O(n^2) |
| `final_prices_find.kara` | each discount found with `prices.iter().skip(i + 1).find(\|q\| q <= p)`, an iterator chain in place of the inner loop, and `unwrap_or(0)` where none is. O(n^2) |
| `final_prices_right.kara` | the items walked from the right, a stack holding the prices after the current one that could still be a discount: those greater than it are dropped, since it comes first and is smaller, and what is left on top is its discount, `after.last() ?? 0`. O(n) |
| `final_prices_solution.kara` | a Rust solution as LeetCode's Rust users write it (`mut prices: Vec<i32>`, `prices[i + 1..].iter().find(\|&&p\| p <= prices[i])`, `if let Some(&d)`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 9 lines: LeetCode's three examples and four
more, one price, every price the same, rising and falling (`[3,9,27,81]`
and `[54,18,6,3]`); the constraints' most, 500 prices from 1 to 1000
(`500 prices: paid 123114`); and 3000 random shops of 1 to 60 prices,
from 1 to top, top from 1 to 1000, each answer folded into a checksum
(`3000 random shops: checksum 458087627`). `final_prices.py` mirrors the
★ arm, and its output is byte-identical. Every arm gives the same
output under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the ★, scan and find arms check clean as first written.
The right arm was first written `paid[i] = prices[i] - after.last() ??
0`, which is `(prices[i] - after.last()) ?? 0`, since `??` binds most
loosely of all. Check refused it twice, "expected 'i32', found
'Option[ref i32]'" and "'??' requires an `Option` or a `Result` on the
left, found 'i32'", whose help was to drop the `?? 0`, the wrong edit.
That was B-2026-12-04-10: a comparison, `now > m.get(k) ?? 0`, had been given
the precedence message and its fix (B-2026-11-20-147), but not an
arithmetic operator. Fixed at kara 53c2bd058c: check says "`??` binds more
loosely than `-`", and `karac fix` writes `prices[i] - (after.last() ??
0)`. The Rust solution takes one round of 10 fixes by `karac fix`'s
count, and its diff is: `struct Solution;` to `struct Solution {}`, Rust's `mut prices:
Vec<i32>` to `prices: own Vec[i32]` and `let mut prices = prices;` at the
body's start, the wrapper's parameter to `own` as well, since it hands
the list on, each `Vec<i32>` to `Vec[i32]`, and the `&` and `&&` dropped
from `Some(&d)` and `|&&p|`, since a Kāra pattern matches through a
reference. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: item `i`'s discount is the price at the least `j > i` with
`prices[j] <= prices[i]`, found as the `min()` of the places after `i`
that qualify. LeetCode's examples, the edges, the constraints' most,
and 1992 random shops, half of 1 to 10 prices from 1 to 5, so equal
prices are common, and half of 1 to 500 prices from 1 to top, top from
1 to 1000. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | each item pays from 0 to its price, and the last item its price |
| P3 | 5 more on every price keeps every discount where it was: a discounted item pays the same, the rest 5 more |
| P4 | a last item priced 1 is a discount for every item without one, and pays 1 itself |
| P5 | the first half alone gives each of its items either no discount or the one it had in the whole shop |
| P6 | the ★ arm's answer |

All 60,000 checks pass on every arm: `2000 cases: checksum 153262435,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, finding each
discount by `next` over a generator, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash.

| | edit | failures by property |
|---|---|---|
| M1 | ★: an equal price waits on, so it is no one's discount | P1 1466, P4 1068, P6 5864 |
| M2 | ★: each waiting place takes its own price off | P1 1787, P4 1798, P6 7148 |
| M3 | scan: only a strictly lower price is a discount | P1 1466, P4 1068, P6 1466 |
| M4 | scan: each item is its own discount | P1 2000, P2 2000, P4 2000, P6 2000 |
| M5 | find: the next item is passed over | P1 1859, P4 2000, P6 1859 |
| M6 | find: no discount takes 1 off | P1 2000, P2 2000, P3 2000, P4 2000, P5 1419, P6 2000 |
| M7 | right: an equal price after is dropped | P1 1466, P4 1068, P6 1466 |
| M8 | right: the stack keeps what each item paid | P1 1679, P3 1625, P4 1873, P5 1317, P6 1679 |
| M9 | solution: each item is its own discount | P1 2000, P2 2000, P4 2000, P6 2000 |
| M10 | solution: only a strictly lower price is a discount | P1 1466, P4 1068, P6 1466 |

## Benchmarks

The bench draws 1000 shops of 500 prices once; then makes 40 passes, each punching one price of every shop, chosen from the checksum so far, and asking the ★ arm for its answer, folding each answer into the checksum with each value weighted by its place. The C mirror `malloc`s the answer and the stack each call, Rust and Kāra clone the prices and grow the stack by `push`, and Go copies by `append` and grows the stack the same way. Every implementation prints `40 passes over 1000 shops of 500 prices: checksum 189354859`.

BENCHTAB

Measured by hand with `karac build --release`, best of three on a machine shared with a test run, Kāra takes 0.25 s against Rust's 0.27 s (0.28 s with overflow checks on), C's 0.25 s and Go's 0.33 s; Python takes 5.5 s.
