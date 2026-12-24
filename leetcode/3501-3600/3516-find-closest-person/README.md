# 3516. Find Closest Person

You are given three integers `x`, `y`,
and `z`, representing the positions of
three people on a number line: `x` is
the position of Person 1, `y` is the
position of Person 2, and `z` is the
position of Person 3, who does not move.
Both Person 1 and Person 2 move toward
Person 3 at the same speed. Determine
which person reaches Person 3 first:
return `1` if Person 1 arrives first,
`2` if Person 2 arrives first, and `0`
if both arrive at the same time.

```
x = 2, y = 7, z = 4   -> 1
x = 2, y = 5, z = 6   -> 2
x = 1, y = 5, z = 3   -> 0
```

**Constraints:** `1 <= x, y, z <= 100`.
Each arm is `fn find_closest_person(x:
i64, y: i64, z: i64) -> i64` (the
solution arm as
`Solution.find_closest_person`; the
brute arm as
`find_closest_person_brute`), keeping
LeetCode's own method name
(`findClosest`) for the question. The
arms also handle out-of-constraint
positions (zero, negative, or above
100), which the differential properties
use for translation, reflection and
scaling.

## Approaches

Equal speeds mean the race is decided
before anyone moves: whoever starts
closer to `z` arrives first, and equal
starting distances tie. The three arms
reach that comparison by different
mechanisms -- absolute distances,
squared distances (squaring is strictly
increasing on non-negative distances,
so it preserves both the order and the
tie, with no absolute value), and
stepping both movers one unit per tick
exactly as the statement describes.

| file | mechanism |
|---|---|
| `find_closest_person.kara` ★ | compare `d1 = (x - z).abs()` with `d2 = (y - z).abs()`; smaller distance answers 1 or 2, equality 0; O(1) time, O(1) space |
| `find_closest_person_solution.kara` | the Solution template's arm: sign of `(x - z)^2 - (y - z)^2` -- negative answers 1, positive 2, zero 0; no absolute value anywhere; O(1) time, O(1) space |
| `find_closest_person_brute.kara` | the statement literally: both movers step one unit toward `z` per tick, checking arrival before the first tick and after each; no distance is ever computed; O(\|x - z\| + \|y - z\|) time (at most 99 ticks), O(1) space |
| `differential.kara` | the three arms against an independent oracle (grow a radius `r` around `z` and see whose position the interval `[z - r, z + r]` reaches first -- no stepping, no absolute distance, no squaring), thirteen more properties |

Idiomatic probing notes. Everything
probed worked exactly as written; no
diagnostics and no gaps were found. In
particular `(x - z).abs()` on an `i64`
expression, `else if` chains answering
an `i64` from each branch, a bare
`loop { ... }` with `return` from inside
(the brute arm and the oracle), boolean
equality `(want == 1) == (d1 < d2)` in
the differential properties, and
indexing a `Vec[Vec[i64]]` case table as
`cases[i][0]` all type-check and run as
spelled. No silent workaround is hidden
anywhere.

All three arms print the same 3 lines:
the three examples above plus
`(1,1,1)`, `(1,100,1)`, `(100,1,1)`,
`(100,100,1)`, `(1,2,100)`, `(2,1,100)`,
`(50,50,50)`, `(1,100,50)`,
`(100,1,50)`, `(99,100,100)`,
`(100,99,100)` and `(1,3,2)`, in order
(`1 2 0 0 1 2 0 2 1 0 1 2 2 1 0`); a big
case, 10000 triples with each coordinate
in `1..=100` from the LCG (seed
1234567), every answer folded into the
checksum (`big case: checksum
808204785`); and 1000 random cases from
the LCG (seed 3516: `x`, `y`, `z` each in
`1..=100`, drawn in that order) (`1000
random cases: checksum 700433230`). The
checksums fold in each answer as
`check = (check * 131 + got %
1000000007) % 1000000007`.
`find_closest_person.py` mirrors the ★
arm (absolute-distance comparison) and
its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle:
grow a radius `r` from 0 upward and see
whose position the expanding interval
`[z - r, z + r]` reaches first -- no
stepping of the movers, no absolute
distance and no squaring. 1000 random
cases from the LCG (seed 3516, the same
generation as the harness: `x`, `y`, `z`
each in `1..=100`).

| | property |
|---|---|
| P1 | the three arms equal the expanding-radius oracle |
| P2 | the answer is one of 0, 1, 2 |
| P3 | swapping the movers swaps 1 and 2 and keeps a tie |
| P4 | translating everyone by 7 leaves the answer unchanged |
| P5 | reflecting the line (negating every position) leaves the answer unchanged |
| P6 | scaling every position by 3 leaves the answer unchanged |
| P7 | person 1 already at `z` answers 1, or 0 if person 2 is there too |
| P8 | person 2 already at `z` answers 2, or 0 if person 1 is there too |
| P9 | movers starting together always tie |
| P10 | movers symmetric about `z` (`z - d`, `z + d`) tie |
| P11 | the answer names the strictly smaller absolute distance, 0 exactly on equality |
| P12 | a tie happens exactly when `x == y` or `x + y == 2 * z` (coincide or midpoint) |
| P13 | moving person 1 onto `z` can only help person 1 (never answers 2) |
| P14 | the arms agree |

All 17,000 checks pass: `1000 cases:
checksum 700433230, 17000 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 2000000
random triples, each coordinate in
`1..=100`, from the LCG (seed 3516),
folding every answer into the checksum.
The arm itself is O(1) -- two
subtractions, two absolute values, two
comparisons -- so the workload is
millions of triples to make the run
measurable at all. Every implementation
prints `2000000 random cases: checksum
993988905`; that sink was verified
identical across the Kara, Rust, C and
Python mirrors, and `bench.sh` checks
the compiled Kara sink against the
mirrors before timing. Generation is
inside the timed region for every
implementation; at three LCG draws per
triple against the arm's handful of
operations, generation dominates the
per-triple cost, which is the honest
shape of benchmarking an O(1) arm this
way. The Go mirror is written but
untested -- no Go toolchain on this
machine.

BENCHTAB

Measured by hand under the build lock (load about 1.5--1.7, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 36 ms, Rust 35 ms (35 ms overflow-checks), C 34 ms, Python 2.50 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
