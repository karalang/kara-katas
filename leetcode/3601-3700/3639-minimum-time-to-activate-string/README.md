# 3639. Minimum Time to Activate String

Given a string `s` of length `n`,
an integer array `order` that is a
permutation of `[0, n - 1]`, and an
integer `k`, characters are
replaced by `'*'` one at a time:
starting from time `t = 0`, the
character at index `order[t]` is
replaced at each step. A substring
is valid when it contains at least
one `'*'`, the string is active
when the total number of valid
substrings is at least `k`, and
the answer is the minimum time `t`
at which the string becomes
active, or `-1` when that never
happens. Only the length of `s`
matters, never its letters.

```
s = "abc", order = [1, 0, 2], k = 2 -> 0
s = "cat", order = [0, 2, 1], k = 6 -> 2
s = "xy", order = [0, 1], k = 4 -> -1
```

In the first example the star at
index 1 already lies in 4
substrings (`"*"`, `"a*"`, `"*c"`,
`"a*c"`), at least `k = 2`, so the
answer is 0. In the second the
valid counts at `t = 0, 1, 2` are
3, 5 and 6, so `k = 6` is first
reached at `t = 2`. In the third
there are only 3 substrings in
all, fewer than `k = 4`, so the
answer is -1.

**Constraints:** `1 <= n ==
s.length <= 100000`,
`order.length == n`, `order` a
permutation of `0..n - 1`, `s`
lowercase English letters, and
`1 <= k <= 1000000000`. Each arm
is `fn min_time(s: ref String,
order: ref Vec[i64], k: i64) ->
i64` (the solution arm as
`Solution.min_time`; the brute arm
as `min_time_brute`). The empty
string and `k <= 0` are outside
the constraints but answer -1 and
0 respectively in every arm, as
the harness checks.

## Approaches

Run the process backwards. With
every position starred all
`n * (n + 1) / 2` substrings are
valid, so a `k` above that answers
-1 at once; otherwise the star arm
un-stars positions in reverse
order, keeping the still-starred
positions in a doubly linked list
through left and right neighbour
arrays. Un-starring `i`, whose
nearest still-starred neighbours
are `l` and `r`, destroys exactly
the substrings whose only star was
`i` -- any start in `l + 1..i` and
any end in `i..r - 1`, `(i - l) *
(r - i)` of them -- so each
removal that leaves at least `k`
valid substrings moves the answer
one step earlier, and the first
removal that drops below `k` stops
the walk. The Solution arm guesses
a time instead and counts from
scratch: for a candidate `t` the
starred positions are the first
`t + 1` entries of `order`, the
invalid substrings are exactly
those inside a maximal run of
unstarred positions (a run of
length `m` holds `m * (m + 1) / 2`
of them), and since the valid
count never decreases with `t`,
binary search finds the first
active time. The brute arm is the
literal definition: star
`order[t]`, recount every
substring by walking each start
outward with a seen flag, and stop
at the first `t` reaching `k` --
`O(n^3)`, so it stays off the
constraint ceiling. The
differential checks all three
against an independent oracle that
never counts valid substrings at
all: for every substring it takes
the earliest starring time inside
it, and the answer is the `k`-th
smallest of those times.

| file | mechanism |
|---|---|
| `min_time.kara` ★ | backward simulation: start all-starred with every substring valid, un-star in reverse order through a doubly linked list of still-starred neighbours, subtracting the `(i - l) * (r - i)` substrings whose only star was `i`, until the count would drop below `k`; `O(n)` time, `O(n)` space |
| `min_time_solution.kara` | the Solution template's arm: binary search on `t`, each probe counting valid substrings as the total minus the substrings inside maximal unstarred runs; `O(n log n)` time, `O(n)` space |
| `min_time_brute.kara` | literal definition: star `order[t]` step by step and recount every substring from each start with a seen flag, stopping at the first `t` whose count reaches `k`; `O(n^3)` time, `O(n)` space |
| `differential.kara` | the three arms against an independent oracle (the `k`-th smallest, over all substrings, of the earliest starring time inside the substring -- no linked list, no binary search, no recount), twenty-six properties in all, plus the structured harness cases, the 125 constructed cases, exhaustive sweeps (every permutation of 3 positions at `k` in 1..7 and of 4 positions at `k` in 1..11), and constraint-scale cases at `n = 100000` against closed-form answers (star and Solution arms; the brute arm and oracle cannot run there) |

Idiomatic probing notes. A `Vec`
of `(String, Vec[i64], i64)`
harness cases iterated by
reference and destructured into
the `ref` parameters, `Vec.filled`
neighbour and starred tables with
indexed assignment, a backward
`while` loop over `t`, a `while lo
<= hi` binary search keeping the
best answer seen, nested index
loops with a seen flag per start,
`"a".repeat(n)` for a string of a
given length, building `s` from a
`Vec[char]` through `(b'a' + i as
u8) as char` and
`iter().map().collect()`, the
oracle's `earliest.sort()` on a
`Vec[i64]`, character range checks
`c < 'a' or c > 'z'` over
`s.chars()`, and Fisher-Yates
swaps through a temporary were all
probed with `karac check` and runs
and work as written. No gaps
(classification: none).

All three arms print the same 3
lines. The first line is the
answers of the three examples
above (0, 2, -1) plus extras, in
order: a single character at and
past its only substring; length 2
at `k = 1, 2` and 3 in both
orders; length 4 starred from the
left at `k = 4` and 5, from the
right at `k = 10`, and in the
order `[1, 3, 0, 2]` at `k = 10`
and 9; `k = 1000000000` on length
3; length 5 starred middle-first
at `k = 9` and 10; and the empty
string and `k = 0`, outside the
constraints: `0 2 -1 0 -1 0 0 1 1 0
1 3 3 2 -1 0 1 -1 0`; a big case
folding the 125 constructed cases
with `x`, `y` and `z` each in 0..4
(`s = "abcde"`, `order[i] = (x + i
* step) % 5` with `step = 1 + z`,
or 1 when `z = 4`, and `k = 3 * y +
z + 1`, so `k` runs 1..17 against
15 substrings and 10 cases answer
-1) (`big case: checksum
822383709`); and 1000 random cases
from the LCG (seed `3639`: each
case draws a length `n` uniform in
1..9, takes `s` as the first `n`
lowercase letters, shuffles
`order` by Fisher-Yates, then
draws `k` uniform in `1..total +
3`, so impossible `k` occur; 276
of the 1000 answer -1, 336 answer
0 and 388 answer later) (`1000
random cases: checksum 39186926`).
Every checksum folds an answer as
`check = (check * 131 + answer +
1) % 1000000007`, so -1 folds as 0.
`min_time.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle. The oracle shares no
mechanism with any arm: it records
`pos[i]`, the time position `i` is
starred, and for every substring
takes the earliest `pos` inside it,
the time that substring first
becomes valid. Sorting those
earliest times, the string is
active exactly when at least `k`
of them have arrived, so the
answer is the `k`-th smallest, or
-1 when there are fewer than `k`
substrings in all -- no linked
list of neighbours, no binary
search over gap counts, and no
step-by-step recount. Cases are
1000 random cases from the LCG
(seed `3639`, the same generation
as the harness), the 125
constructed cases, the structured
harness cases, exhaustive sweeps
(every permutation of 3 positions
at every `k` in 1..7, 42 cases,
and every permutation of 4
positions at every `k` in 1..11,
264 cases), and constraint-scale
cases at `n = 100000` against
closed-form answers where the star
and Solution arms run (starring
from the left or right, `k =
100000` answering 0 and `k =
100001` answering 1; from the
left, `k = 1000000000` answering
10557 and `k = total = 5000050000`
answering 99999; the brute arm at
`O(n^3)` and the oracle at
`O(n^2)` substrings cannot run at
that scale).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples, 0, 2 and -1, on the star arm |
| P6 | the answer is -1 exactly when `k` exceeds the total number of substrings, and otherwise a time in `0..n - 1` |
| P7 | `k = 1` answers 0 |
| P8 | `k = total` answers `n - 1` |
| P9 | `k = total + 1` answers -1 |
| P10 | asking for one more valid substring never activates earlier, with -1 ranked as `n` |
| P11 | mirroring every position (`i` becomes `n - 1 - i`) changes nothing |
| P12 | the letters of `s` never matter, only its length |
| P13 | `k` at or below what the first star covers, `(p + 1) * (n - p)` for `p = order[0]`, answers 0 |
| P14 | an answer past 0 means the first star alone fell short of `k` |
| P15 | for attainable `k`, the answer is `n - 1` exactly when `k = total` |
| P16 | `k <= total - 1` answers at most `n - 2` when `n >= 2` |
| P17 | the generated `order` is a permutation of `0..n - 1` |
| P18 | `k <= n` answers 0, since the first star covers at least `n` substrings wherever it lands |
| P19 | the structured harness cases, all arms against the oracle |
| P20 | the 125 constructed cases, all arms against the oracle, folding to the harness big checksum |
| P21 | exhaustive: every permutation of 3 positions at `k` in 1..7 and of 4 positions at `k` in 1..11, all three arms against the oracle |
| P22 | constraint scale at `n = 100000`: left and right orders at `k = 100000` and 100001 answering 0 and 1, left order at `k = 1000000000` answering 10557 and at `k = total` answering 99999 (star and Solution arms) |
| P23 | each generated case is in the valid domain: length 1..9, lowercase `s`, `order` a permutation, `k` in `1..total + 3` |
| P24 | the star arm is deterministic |
| P25 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P26 | impossible, immediate and later answers all actually occur among the random cases |

All 20,365 checks pass: `1000
cases: checksum 39186926, 20365
checks over 3 arms: 0 failures`.
The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 10
queries, each at the constraint
ceiling of `n = 100000` generated
in the loop from the LCG seeded
`3639` (`state = (state *
1103515245 + 12345) % 2147483648`,
draw `state / 65536`), continuing
across queries. Each query draws
`k` first, from two draws as
`900000000 + (hi * 32768 + lo) %
100000000`, so `k` lies in
900000000..999999999, near the top
of its constraint range, then
builds `order` by taking positions
from the two ends inward: at each
step a draw chooses the leftmost
or rightmost remaining position.
Starring from the ends keeps the
valid substrings growing slowly --
the unstarred middle is one
interval -- so the answer lands
near `t = 10000` rather than at
the first star, while the backward
walk still un-stars about 90000
positions per query. The string
`s` is `"a"` repeated 100000
times, built once, since only its
length matters (the C mirror takes
that length directly). Generation
is inside the timed region for
every implementation. The sink
folds every answer as `check =
(check * 131 + answer + 1) %
1000000007`. Every implementation
prints `10 cases: checksum
851075716`; that sink was verified
on the Kara bench source (`karac
check` and `karac __mir-run`), the
Rust mirror (`rustc -O`, and the
overflow-checks twin), the C
mirror (`cc -O2`, `clang -O3` and
`gcc -O2`) and the Python mirror. The Kara bench binary is
built and measured by the
coordinator (`bench.sh`, generated
by `scripts/new-bench.sh`, builds
with `karac build --release`); the
Go mirror is untested, no Go
toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~2.0-3.1, relative only; sinks identical kara/rust/rust-overflow/c/python):

Measured whole-process medians to
be filled in by the coordinator
(parent) under the bench lock:

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 18 ms |
| Rust (`rustc -O`) | 24 ms |
| Rust (`rustc -O`, overflow-checks) | 25 ms |
| C (`clang -O3`) | 13 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.76 s |
