# 3317. Find the Number of Possible Ways for an Event

You are given three integers `n`, `x` and `y`. An event is held for `n`
performers, and there are `x` stages. Each performer is assigned one of
the stages; the performers on one stage form a band, and some stages
may be empty. After the performances the jury gives each band a score
from 1 to `y`. Return the number of ways the event can take place,
modulo `10^9 + 7`. Two events differ if any performer is on a different
stage or any band gets a different score.

```
n = 1, x = 2, y = 3  ->  6
n = 5, x = 2, y = 1  ->  32
n = 3, x = 3, y = 4  ->  684
```

**Constraints:** `1 <= n, x, y <= 1000`.

## Approaches

| file | mechanism |
|---|---|
| `ways.kara` ★ | performers seated one at a time: `used[j]` the ways to send those so far to exactly `j` stages, picked in order; the next one joins one of the `j` or opens one of the `x - j` left, and the answer sums `used[j] y^j`. O(n x) |
| `ways_stirling.kara` | by Stirling numbers of the second kind: `S(n, k)` bands, placed on `k` of the `x` stages in `x (x - 1) ... (x - k + 1)` ways and scored in `y^k`; the table built row by row in a `Vec[Vec[i64]]`. O(n min(n, x)) |
| `ways_onto.kara` | by inclusion and exclusion: the maps onto exactly `k` chosen stages are `sum of (-1)^i C(k, i) (k - i)^n`; binomials from factorials and their inverses by Fermat's little theorem, read through a closure. O(x^2 log n) |
| `ways_memo.kara` | top down: `rest(i, j)` the scored ways to seat performers `i` on with `j` stages in use, memoized in a struct that holds `n`, `x`, the powers of `y` and the memo, passed as `mut ref`. O(n x) states |
| `ways_solution.kara` | a Rust solution as LeetCode's Rust users write it: a full Stirling table, then `perm` and `pow_y` built up together, with a `const MOD` inside the method; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and two
more (one stage, and one score), on one line; then 1000 for each, the
constraints' most, and with one of them 1, and `n = 1000, x = 37, y =
999`; then 2000 random events, each of `n`, `x` and `y` from 1 to 40,
folded into a checksum. `ways.py` mirrors the ★ arm, and its output is
byte-identical.

```
[6, 32, 684, 5, 81]
[295964505, 1000, 1000000, 524700271, 353388340]
2000 random events: checksum 794063592
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every one of the `x^n` ways to send each performer to a
stage, counted one by one, each worth `y` to the power of the stages it
uses, summed without a modulus and reduced at the end. It draws 2000
random events of 1 to 6 performers, 1 to 5 stages and scores from 1 to
30, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's, modulo `10^9 + 7` |
| P2 | one stage: `y`, every performer on it |
| P3 | one score: `x^n`, every way to send the performers |
| P4 | one performer: `x y` |
| P5 | two performers: `x y`, both on one stage, and `x (x - 1) y^2`, on two |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 events: checksum 526488481, 60000 checks over 5 arms: 0
failures` under every lane in Verification. A Python reading of the
same events, `y ** len(set(a))` summed over every
`itertools.product(range(x), repeat=n)`, gives the same checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a new stage chosen from all x, not the x - j left | P1 1316, P3 1316, P5 1575, P6 1316 |
| M2 | ★: the scores counted once fewer | P1 1928, P2 1928, P4 1928, P5 1928, P6 1928 |
| M3 | stirling: a performer joining a band not multiplied by the k bands | P1 1041, P3 1041, P6 1041 |
| M4 | stirling: the bands' stages chosen without order | P1 1316, P3 1316, P5 1575, P6 1316 |
| M5 | onto: every term added, none taken off | P1 1316, P3 1316, P5 1575, P6 1316 |
| M6 | onto: (k - i)^n read as (k - i)^(n - 1) | P1 1645, P2 329, P3 1645, P4 2000, P5 1575, P6 1645 |
| M7 | memo: a performer joining a stage in use counted once, not j times | P1 1041, P3 1041, P6 1041 |
| M8 | memo: a new stage opened from x - j - 1 | P1 2000, P2 2000, P3 2000, P4 2000, P5 2000, P6 2000 |
| M9 | solution: the Stirling recurrence's j left off | P1 1041, P3 1041, P6 1041 |
| M10 | solution: the stages picked from x + 1 | P1 2000, P2 2000, P3 2000, P4 2000, P5 2000, P6 2000 |

## Benchmarks

The bench runs the ★ arm on 80 events with `n` and `x` from 501 to 1000
and `y` from 1 to 1000, near the constraints' most, all drawn before
any is answered, in all five languages. Every implementation prints `80
events: checksum 349223390`.

BENCHTAB

## Verification

All five arms print the same output as `ways.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

All four arms of my own checked clean as written: a top-level `const
MOD: i64`, `.map(|(n, x, y)| ..)` over an array of tuples, `min(i, top)`
in a range bound, a closure `|a: i64, b: i64| fact[a] * inverse[b] % MOD
* inverse[a - b] % MOD` that reads two `Vec`s and is called like a
function, `e >>= 1` and `e & 1 == 1`, and a recursive function taking a
struct as `mut ref` and writing `event.memo[i][j]`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 13 fixes; a second run found nothing left. `struct Solution
{}` was added; `(n as usize, x as usize, y as i64)` became `as i64` for
all three; `vec![vec![0i64; n + 1]; n + 1]` became `Vec.filled(n + 1,
Vec.filled(n + 1, 0))`; `j as i64` and `(x - i + 1) as i64` lost their
casts; `0i64` and `1i64` lost their suffixes; and in the glue
`Solution::` became `Solution.` and the closing `as i64` was dropped.
`const MOD: i64 = 1_000_000_007;` inside the method, `1..=n`,
`n.min(x)` and `ans as i32` passed as written.
