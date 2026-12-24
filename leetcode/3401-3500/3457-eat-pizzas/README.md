# 3457. Eat Pizzas!

You are given an integer array `pizzas` of size `n`, where
`pizzas[i]` represents the weight of the `i`th pizza. Every
day, you eat exactly 4 pizzas. When you eat pizzas of
weights `W`, `X`, `Y`, and `Z`, where `W <= X <= Y <= Z`,
you gain the weight of only 1 pizza: on odd-numbered days
(1-indexed) you gain `Z`, and on even-numbered days you
gain `Y`. Find the maximum total weight you can gain by
eating all the pizzas optimally. It is guaranteed that `n`
is a multiple of 4, and each pizza can be eaten only once.

```
pizzas = [1,2,3,4,5,6,7,8]      ->  14
pizzas = [2,1,1,1,1,1,1,1]      ->  3
```

**Constraints:** `4 <= n == pizzas.length <= 2 * 10^5`;
`1 <= pizzas[i] <= 10^5`; `n` is a multiple of 4. The
answer can reach about `5 * 10^9` (50000 days gaining up
to `10^5` each), past `i32`, so each arm is
`fn max_weight(pizzas: Vec[i64]) -> i64` (the solution arm
as `Solution.max_weight`; the brute arm as
`max_weight_brute`).

With `d = n / 4` days there are `(d + 1) / 2` odd days and
`d / 2` even days. An odd day gains its heaviest pizza, so
the odd days take the `(d + 1) / 2` heaviest pizzas
outright, padded with the lightest. An even day gains its
second heaviest, so it must spend one pizza heavier than
its gain: below the odd days' pizzas the even gains are
every second pizza, starting one below the first even
day's spent pizza. The three arms differ in how they
produce that descending rank order.

## Approaches

| file | mechanism |
|---|---|
| `eat_pizzas.kara` ★ | sort once with `pizzas.sorted()`, then read the gains off the ranks in one chain each: `p.iter().rev().take(odd).sum()` for the odd days and `p.iter().rev().skip(odd + 1).step_by(2).take(even).sum()` for the even days, the skipped ranks being the pizzas spent above each even gain |
| `eat_pizzas_solution.kara` | the Solution template's arm: no sort, a largest-first `PriorityQueue[i64]` holding every pizza, popped in descending order -- the first `odd` pops are the odd gains, then each even day pops one pizza to spend and one to gain; the pizzas never popped are the light padding |
| `eat_pizzas_brute.kara` | counting by weight instead of ordering the pizzas: a frequency table over the whole stated weight range (`Vec.filled(100001, 0)`), walked from the heaviest weight present down, handing out descending ranks and adding a weight exactly when its rank is a gaining rank; relies on the `10^5` weight bound, which the other arms do not |
| `differential.kara` | the three arms against an exhaustive partition oracle, eight more properties |

Idiomatic probing notes. `pizzas.sorted()` on the borrowed
parameter works as written and is what the star arm uses;
the Rust-shaped `let mut p = pizzas; p.sort();` is rejected
(`error[E0517]`: `p` is bound from the bare parameter
`pizzas`, which borrows, so `p.sort` cannot modify it --
declare `own`/`mut ref` or copy), so no feature gap is
filed: the copying sort the arm wants is there as
`sorted()`, and `pizzas.clone()` then `sort()` also works.
The descending rank chains `iter().rev().take(..).sum()`
and `.skip(..).step_by(2).take(..).sum()`, the solution
arm's `PriorityQueue[i64]` with `PriorityQueue.max_first()`
and `heap.pop().unwrap()`, and the brute arm's
`Vec.filled(100001, 0)` frequency table (the deprecated
`vec![0; 100001]` spelling is rejected with a warning
pointing at `Vec.filled`) and `pizzas.iter().max().unwrap()`
all work as written. No other feature gap found; nothing
here needs a ledger row.

All three arms print the same 3 lines: the examples above
plus `[10,20,30,40]`, `[5,5,5,5]`, `[1,100,2,3]`,
`[1..12]`, `[1..16]`, eight `7`s,
`[100000,99999,1,1,1,1,1,1]`, `[8,7,6,5,4,3,2,1]`,
`[3,1,4,1,5,9,2,6]`, and `[1,1,1,100000]`
(`14 3 40 5 100 32 55 14 100001 14 14 100000`); a big
case, the constraint-maximum 200000 pizzas with weights
`1..100000` each twice (`big case: 4218775000`, past
`i32`); and 2000 random cases from the LCG (1..3 days, so
4, 8 or 12 pizzas, weights in `1..100`)
(`2000 random cases: checksum 896111846`). The checksum
folds each answer in as
`check = (check * 131 + got) % 1000000007`.
`eat_pizzas.py` mirrors the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms and an
exhaustive partition oracle: the first uneaten pizza
anchors one day, the other three are chosen from the
uneaten pizzas after it, and that day may be any of the
remaining odd or even days -- anchoring it to the next day
would wrongly fix its parity, since the groups can be
dealt to the days in any order (an earlier oracle that did
fix the parity failed 1116 checks against the arms; the
arms were right). The best total over all groupings and
parities wins, with no rank arithmetic anywhere. 1500
random cases from the same LCG generation as the harness.

| | property |
|---|---|
| P1 | the three arms equal the exhaustive partition oracle |
| P2 | reversing the array preserves the answer |
| P3 | scaling every weight by 3 scales the answer by 3 |
| P4 | adding 7 to every weight adds `7 * days` to the answer |
| P5 | a constant array gains the constant every day |
| P6 | one day alone gains its heaviest pizza |
| P7 | the answer is between the heaviest pizza and `days` times it |
| P8 | making one pizza heavier cannot lower the answer |
| P9 | the arms agree |

All 18,000 checks pass: `1500 cases: checksum 872250694,
18000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100 random arrays from the LCG
(200000 pizzas each, the constraint maximum, weights in
`1..100000`), folding each case's answer into the
checksum. Every implementation prints
`100 random cases: checksum 199936471`; that sink was
verified identical across the Kara, Rust, C and Python
mirrors. Generation is inside the timed region for every
implementation, and at 20 million LCG steps per run it is
a large share of the work next to 100 sorts of 200000
weights, so the compiled implementations cluster together
and the numbers partly price the generator.

BENCHTAB

Measured by hand under the build lock (load average
about 3.1 at the start, about 1.3 by the end, with
sibling workers on the same VM, so the medians are soft;
C's `qsort` pays a comparator call per comparison, which
is why it trails the inlined sorts so far), one warmup
run then medians of 5 runs:
Kara 597 ms, Rust 899 ms (906 ms with overflow
checks on), C 4179 ms, and Python 16.9 s (median of 3).
The Go mirror is written but untested -- no Go toolchain
on this machine.
