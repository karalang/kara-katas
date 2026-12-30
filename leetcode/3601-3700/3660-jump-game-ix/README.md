# 3660. Jump Game IX


You are given an integer array
`nums`. From any index `i`, you can
jump to another index `j` under the
following rules: jump to index `j`
where `j > i` is allowed only if
`nums[j] < nums[i]`, and jump to
index `j` where `j < i` is allowed
only if `nums[j] > nums[i]`. For
each index `i`, find the maximum
value in `nums` that can be reached
by following any sequence of valid
jumps starting at `i`. Return an
array `ans` where `ans[i]` is the
maximum value reachable starting
from index `i`.

```
nums = [2,1,3] -> [2,2,3]
nums = [2,3,1] -> [3,3,3]
```

In the first example, index 0 cannot
climb to the 3 on its right, because
rightward jumps only land on smaller
values, so it answers 2; index 1
jumps left to the 2; and index 2 is
the maximum. In the second, index 0
jumps right down to the 1 and then
left up to the 3, so every index
answers 3.

**Constraints:** `1 <= nums.length <=
10^5`, `1 <= nums[i] <= 10^9`. Each
arm is `fn jump_game_ix(nums: ref
Vec[i64]) -> Vec[i64]` (the solution
arm as `Solution.jump_game_ix`; the
brute arm as `jump_game_ix_brute`).
The arms also answer the degenerate
cases outside the constraints: an
empty array answers an empty array,
and zero and negative values follow
the same jump rules.

The key observation is that a dip
bridges. Let `pre[i]` be the maximum
of `nums[0..=i]` and `suf` the
minimum of the values strictly right
of `i`. If `pre[i] > suf`, then from
`i` one can reach the position
holding `pre[i]` (jump left to it,
or it is `i` itself), jump right
down to the position holding `suf`,
and from there reach whatever
`i + 1` reaches, so `ans[i] =
ans[i + 1]`. Otherwise every value
right of `i` is at least `pre[i]`,
no rightward jump from a value of at
most `pre[i]` lands anywhere new,
and the best reachable is `pre[i]`
itself. The last index answers the
global maximum, jumping left
straight to it. Scanning right to
left with the running suffix minimum
therefore fills the whole answer
once the prefix maxima are known.

## Approaches


The star arm is that scan: prefix
maxima left to right, then the
answer right to left against the
running suffix minimum. The Solution
arm builds components instead: a
stack of `(maximum, length)` pairs
with non-decreasing maxima, where a
new value absorbs every previous
component whose maximum exceeds it
-- that maximum jumps right down to
the new value, so the components are
one -- and each component is then
filled with its maximum. The brute
arm is the statement literally: from
each start index it walks the jump
graph, trying every other index and
following the jump exactly when the
rule for its direction allows it,
and reports the largest visited
value. It assumes nothing about
prefix maxima or components, which
is what lets it validate the other
arms' modelling. The differential
checks all three against an
independent oracle that builds both
the prefix-maximum and suffix-minimum
arrays outright and cuts the array
wherever the prefix maximum up to
`i` is at most the suffix minimum
after `i`, filling each block with
its maximum.

| file | mechanism |
|---|---|
| `jump_game_ix.kara` ★ | prefix maxima, then a right-to-left scan: `ans[i] = ans[i + 1]` when `pre[i]` exceeds the suffix minimum right of `i`, else `pre[i]`; `O(n)` time, `O(n)` space |
| `jump_game_ix_solution.kara` | the Solution template's arm: monotonic stack of `(maximum, length)` components, a new value absorbing every previous component whose maximum exceeds it, each component filled with its maximum; `O(n)` time, `O(n)` space |
| `jump_game_ix_brute.kara` | literal definition: from each start, walk the jump graph over all pairs, following a jump exactly when its direction's rule allows it, largest visited value wins; `O(n^3)` worst case, small arrays only |
| `differential.kara` | the three arms against an independent oracle (prefix-maximum and suffix-minimum arrays built outright, cut wherever the former up to `i` is at most the latter after `i` -- no recurrence, no component stack, no jump graph), twenty-four properties in all, plus the structured harness cases, degenerate inputs, arrays at the `n = 10^5` ceiling, the 200 big-case arrays, and the 1000 random cases |

Idiomatic probing notes. Building
the answer as a `Vec` of zeros and
assigning into it while scanning
`(0..n - 1).rev()` in the star arm;
a stack of `(i64, i64)` tuples,
peeking with `stack[stack.len() -
1]` and absorbing with
`stack.pop().unwrap()`, in the
Solution arm; and a `Vec[bool]` of
visited flags indexed and assigned
in place, with the frontier as a
`Vec[i64]` stack, in the brute arm
were all probed with `karac check`
and runs and work as written. No
gaps (classification: none).

All three arms print the same 3
lines. The first line is the two
examples plus extras, each answer
comma-separated and cases separated
by `; `: a single element; an equal
pair, between which no jump is legal
either way; ascending, where nothing
climbs; descending, where everything
reaches the front; `[1, 3, 2]`
answering `[1, 3, 3]`; `[3, 1, 2]`
answering all 3s; a doubled value
beside a smaller one, both ways
round; `[11, 18, 11]`, where the
first 11 cannot reach the 18 on its
right; `[30, 21, 5, 35, 24]`, where
the dip to 5 bridges everything to
the 35; `[4, 1, 3, 2]` answering all
4s; two separate components,
`[2, 1, 4, 3]` answering
`[2, 2, 4, 4]`; `[3, 4, 1, 2]`
answering all 4s; `[1, 4, 3, 2]`
answering `[1, 4, 4, 4]`; three
arrays each bridged to its maximum
(`[5, 4, 6, 1, 2]`, `[2, 5, 1, 4,
3]`, `[6, 1, 2, 3]`); `[1, 2, 1, 2]`
answering `[1, 2, 2, 2]`; the value
ceiling bridged by a 1 and
unbridged; three equal values;
`[9, 8, 10, 7]` answering all 10s;
and `[8, 9, 7, 10]`, where the dip
to 7 reaches the 9 but nothing
reaches the 10 on the far right:
`2,2,3; 3,3,3; 1; 5,5; 1,2,3;
3,3,3; 1,3,3; 3,3,3; 2,2,2; 1,2,2;
11,18,18; 35,35,35,35,35; 4,4,4,4;
2,2,4,4; 4,4,4,4; 1,4,4,4;
6,6,6,6,6; 5,5,5,5,5; 6,6,6,6;
1,2,2,2; 1000000000,1000000000,1000000000;
1,1000000000; 7,7,7; 10,10,10,10;
9,9,9,10`; a big case folding 200
deterministic arrays of length 10,
`nums[i] = 1 + (5i + 3t + i * t) % 9`
for `t` in `0..200` (`big case:
checksum 767214313`); and 1000
random cases from the LCG (seed
`3660`: length uniform in `1..11`,
values uniform in `1..6`, small
enough for the brute arm's jump
graph, with 650 reaching the global
maximum from index 0 and 833 lifting
some index above its own value)
(`1000 random cases: checksum
50635666`). Every checksum folds
each answer element in order as
`check = (check * 131 + ans[i]) %
1000000007`. `jump_game_ix.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential


`differential.kara` holds copies of
the three arms and an independent
oracle. The oracle shares no
mechanism with any arm: it builds
both the prefix-maximum and the
suffix-minimum arrays outright and
cuts the array wherever the prefix
maximum up to `i` is at most the
suffix minimum after `i`, filling
each block with its maximum -- no
right-to-left recurrence as in the
star arm, no component stack as in
the Solution arm, and no jump graph
as in the brute arm. It does share
the component modelling with the
Solution arm; the brute arm, which
walks the jump graph literally, is
what validates that modelling
against the statement, and it agrees
with the oracle on every case. Cases
are 1000 random cases from the LCG
(seed `3660`, the same generation as
the harness), the 200 deterministic
big-case arrays, the structured
harness cases, degenerate inputs
(the empty array and zero and
negative values), and arrays at the
length ceiling (ascending answering
itself, descending answering the
maximum everywhere, and a varied
array where the star and Solution
arms and the oracle must agree,
ending at the global maximum with a
non-decreasing answer; brute arm
excluded, since its jump graph is
for small arrays). The checksum
folds in each oracle answer element
as in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle (the literal jump-graph check) |
| P4 | the arms agree with each other |
| P5 | the examples, `[2, 2, 3]` and `[3, 3, 3]` |
| P6 | one answer entry per index, each at least the starting value |
| P7 | the answer is non-decreasing |
| P8 | every answer entry is a value occurring in the array |
| P9 | the last index answers the global maximum |
| P10 | relabeling every value by adding 100 shifts the answer by 100 |
| P11 | the order-preserving relabeling `x -> 3x + 1` transforms the answer entrywise |
| P12 | appending a new maximum beyond everything changes no earlier answer and answers itself |
| P13 | prepending a new maximum makes every answer that maximum |
| P14 | appending a value below everything bridges every index to the global maximum |
| P15 | duplicating each element duplicates each answer |
| P16 | the ascending rearrangement answers itself |
| P17 | the descending rearrangement answers the global maximum everywhere |
| P18 | the star arm is deterministic |
| P19 | the generated case is in the valid domain |
| P20 | the structured harness cases, all arms against the oracle |
| P21 | degenerate inputs against the oracle, and arrays at the `n = 10^5` ceiling on the star and Solution arms and the oracle |
| P22 | the 200 big-case arrays, all arms against the oracle, folding to the harness big checksum |
| P23 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P24 | both regimes actually occur among the random cases (index 0 reaching the global maximum 650 times and falling short 350, with 833 cases lifting some index) |

All 18,709 checks pass: `1000 cases:
checksum 50635666, 18709 checks over
3 arms: 0 failures`. The checksum
folds in each oracle answer element
as in the harness.

## Benchmarks


The bench runs the ★ arm on 120
cases generated in the loop. Each
case has `n = 25000` values drawn
from the LCG seeded `3660` (`state =
(state * 1103515245 + 12345) %
2147483648`, draw `state / 65536`),
continuing across cases. The first
draw of a case picks the shape by
its parity, 60 cases each: even,
values uniform in `1..1000`, where a
deep dip bridges nearly everything
to near the maximum; odd, values
`1 + i + draw % 7`, ascending with
local dips, where most indices
answer near their own value. Either
way the whole array is scanned twice
-- prefix maxima left to right, then
the answer right to left against the
suffix minimum -- and every answer
element is folded into the sink, so
no case exits early. Generation is
inside the timed region for every
implementation. The sink folds each
answer element in order as `check =
(check * 131 + ans[i]) %
1000000007`. Every implementation
prints `120 cases: checksum
300640240`; that sink was verified
on the Kara bench source (`karac
check` and `karac __mir-run`), the
Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror
(`cc -O2`) and the Python mirror.
The Kara bench binary is built and
measured by the coordinator
(`bench.sh`, generated by
`scripts/new-bench.sh`, builds with
`karac build --release`); the Go
mirror is untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~0.6-1.5, relative only; sinks identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 51 ms |
| Rust (`rustc -O`) | 117 ms |
| Rust (`rustc -O`, overflow-checks) | 100 ms |
| C (`clang -O3`) | 54 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 2.29 s |
