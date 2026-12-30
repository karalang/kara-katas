# 3680. Generate Schedule


There are `n` teams, numbered `0` to
`n - 1`. Generate a schedule with one match
per day such that every pair of teams meets
exactly twice, once with each team at home
-- every ordered pair `(home, away)` with
`home != away` occurs exactly once -- and no
team plays on two consecutive days. Return
any valid schedule, or an empty schedule if
none exists.

```
n = 3 -> []
n = 5 -> [[1, 4], [2, 3], [4, 0], [3, 1],
          [2, 0], [3, 4], [0, 1], [4, 2],
          [0, 3], [1, 2], [4, 3], [0, 2],
          [4, 1], [3, 2], [1, 0], [2, 4],
          [1, 3], [0, 4], [2, 1], [3, 0]]
```

The `n = 5` schedule has `5 * 4 = 20`
matches: every ordered pair of distinct
teams occurs once, and consecutive matches
are disjoint -- `[1, 4]` then `[2, 3]`, then
`[4, 0]`, and so on, no team appearing on
two days in a row. Any other schedule with
those two properties is equally acceptable;
the three arms below return three different
ones. The constraints are `2 <= n <= 50`.
Each arm is `fn generate_schedule(n: i64) ->
Vec[Vec[i64]]` (the solution arm as
`Solution.generate_schedule`; the brute arm
as `generate_schedule_brute`). The arms also
answer `n < 2`, outside the constraints,
with an empty schedule.

Small `n` is impossible, and the threshold
is exact. Two consecutive matches use four
distinct teams, so `n = 2` and `n = 3` fail
at once. For `n = 4`, a match uses two of
the four teams and the next match must avoid
both, so it is forced to be exactly the
complementary pair; the match after that is
forced back to the first pair, and so on.
The whole schedule would alternate between
one unordered pair and its complement, but
all six unordered pairs have to appear, so
no schedule exists for `n = 4` either. From
`n = 5` on, schedules always exist -- the
two constructions below produce one for
every `n` in `5..50`, and the differential
validates both at every such `n`.

Because any valid schedule is accepted, the
arms cannot be compared by identity. The
harness and the differential therefore fold
validity and length (and so emptiness),
never the schedule itself: a case encodes as
`valid * 10000 + length`, where `valid` is 1
exactly when an independent validator accepts
the schedule for that `n` -- empty for
`n <= 4`, otherwise all `n * (n - 1)` ordered
pairs once each with no team on consecutive
days. Only the examples line shows the
encoding directly, as `valid:length` tokens.

## Approaches


The star arm builds the schedule from
circle-method rounds. With `N = n` for even
`n` and `N = n + 1` for odd `n` (a dummy bye
team), round `r` pairs `r` with the fixed
team `N - 1` and `(r + k)` with `(r - k)`
modulo `N - 1` for `k = 1..N / 2 - 1`,
dropping any pair that touches the dummy;
each round is a matching covering every
unordered pair exactly once across rounds.
Matches inside a round are pairwise
disjoint, so only round boundaries can clash.
For `n >= 6` a round has at least three
matches and the previous match's two teams
meet at most two of them, so some match in
the round is disjoint from the previous
match; the arm emits such a match first and
the rest of the round after it. The rounds
are played once as listed (the home leg) and
once with every match reversed (the away
leg), giving each ordered pair exactly once.
`n = 5` is the tight case -- two matches per
round, so a boundary choice can trap the
next round, and the rounds in their natural
order admit no valid ordering at all -- so it
uses a fixed round order per leg, `[0, 2, 1,
3, 4]` then `[1, 0, 3, 2, 4]`, with the same
disjoint-first rule inside each round. The
Solution arm groups ordered pairs by
difference class instead: class `d` holds the
matches `(a, a + d mod n)`, two of which
share a team exactly when their `a` values
differ by `0`, `d` or `-d`. For `d` other
than `1` and `n - 1` the order `a = 0, 1, 2,
...` has step 1, which is neither `d` nor
`-d`; for `d = 1` and `d = n - 1` the order
evens-then-odds has steps 2 and one
even-to-odd step (`3 - n` for even `n`,
`2 - n` for odd `n`), none of which is `1` or
`-1` modulo `n` once `n >= 5`. Adding a
constant offset to a class changes no step,
and at most four offsets make the class's
first match clash with the previous class's
last, so with `n >= 5` some offset starts the
class safely. The brute arm is depth-first
backtracking over the ordered pairs in
difference order, first-fit: it tries the
first unused pair disjoint from the previous
day and backtracks when none fits, returning
empty when the search is exhausted -- which
is how it answers `n = 2, 3, 4`, with no
impossibility shortcut. The differential
checks all three against an independent
validator oracle that shares no mechanism
with any arm.

| file | mechanism |
|---|---|
| `generate_schedule.kara` ★ | circle-method rounds (matchings), each round emitted disjoint-match-first so round boundaries never clash, home leg then reversed away leg; fixed round order for the tight `n = 5`; `O(n^2)` time and space |
| `generate_schedule_solution.kara` | the Solution template's arm: difference classes `d = 1..n - 1`, plain `a` order except evens-then-odds for `d = 1` and `d = n - 1`, each class offset so its first match is disjoint from the previous class's last; `O(n^2)` time and space |
| `generate_schedule_brute.kara` | DFS backtracking, first-fit over the ordered pairs in difference order; exponential worst case, harness and differential keep `n <= 10` |
| `differential.kara` | the three arms against an independent validator oracle (empty iff `n <= 4`, else length `n * (n - 1)`, all ordered pairs once, no consecutive share -- no rounds, no difference classes, no search), twenty-two properties in all, star and Solution validated at every `n` in `2..50` and brute at `2..10`, plus the structured harness cases, degenerate and boundary inputs, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes.
`Vec[Vec[Vec[i64]]]` for the star arm's
rounds, `schedule[schedule.len() - 1][0]` for
the previous match, `matches[idx].clone()` to
emit a round out of order, `Vec.filled` for
seen tables, `a % 2 == 0` to split evens from
odds in the Solution arm, recursion carrying
`mut ref Vec[i64]` and
`mut ref Vec[Vec[i64]]` state with `continue`
and `schedule.pop()` in the brute arm, and
`schedule.clone()` with element assignment,
`reverse()` on a clone, and `Vec[Vec[i64]]`
equality in the differential were all probed
with `karac check` and runs and work as
written. No gaps (classification: none).

All three arms print the same 3 lines,
folding validity and length only, since they
return different valid schedules. The first
line is the examples `n = 3` and `n = 5` plus
extras `n = 2, 4, 6, 7, 8, 9, 10`, each token
`valid:length`: `1:0 1:20 1:0 1:0 1:30 1:42
1:56 1:72 1:90`; a big case of 200
deterministic cases, case `t` with `n = 2 + t
% 9` cycling through `2..10` (`big case:
checksum 479889098`); and 1000 random cases
from the LCG (seed `3680`, `n = 2 + next % 9`,
again `2..10` -- 325 cases answer empty and
675 a full schedule) (`1000 random cases:
checksum 912114178`). Every checksum folds
each encoding `valid * 10000 + length` as
`check = (check * 131 + code) % 1000000007`.
`generate_schedule.py` mirrors the ★ arm and
its output is byte-identical.

## Differential


`differential.kara` holds copies of the three
arms and an independent validator oracle. The
oracle shares no mechanism with any arm: it
builds no circle-method rounds as in the star
arm, groups no difference classes as in the
Solution arm, and runs no search as in the
brute arm. It checks the statement directly:
the schedule is empty exactly when `n <= 4`,
and otherwise it has `n * (n - 1)` matches,
every ordered pair of distinct in-range teams
occurs exactly once, and consecutive matches
share no team. The star and Solution arms are
validated at every `n` in `2..50` -- so both
constructions are verified valid on the whole
constraint range, feasible `n = 5..50` and
impossible `n = 2, 3, 4` alike -- and the
brute arm at every `n` in `2..10`. Cases also
include the structured harness cases,
degenerate inputs (`n = 0, 1`), boundary sizes
(`n = 4, 5, 49, 50`), the 200 big cases, and
the 1000 random cases. The checksum folds each
encoding as in the harness.

| | property |
|---|---|
| P1 | the star arm is valid against the oracle at every `n` in `2..50` |
| P2 | the Solution arm is valid against the oracle at every `n` in `2..50` |
| P3 | the brute arm is valid against the oracle at every `n` in `2..10` |
| P4 | the arms agree on length and emptiness (not identity) |
| P5 | the examples: `n = 3` empty and `n = 5` valid with 20 matches, all arms |
| P6 | the length formula: 0 for `n <= 4`, else `n * (n - 1)` |
| P7 | empty exactly when `n <= 4` |
| P8 | every ordered pair occurs exactly once |
| P9 | no team plays on consecutive days |
| P10 | every team is home `n - 1` times and away `n - 1` times |
| P11 | every unordered pair meets exactly twice |
| P12 | each arm is deterministic |
| P13 | reversing a schedule keeps it valid |
| P14 | swapping home and away in every match keeps it valid |
| P15 | relabeling team `i` as `n - 1 - i` keeps it valid |
| P16 | the structured harness cases, all arms against the oracle |
| P17 | degenerate `n = 0, 1` answer empty; boundary lengths at `n = 4, 5, 49, 50` are exact |
| P18 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P19 | the 1000 random cases, all arms against the oracle, folding to the harness random checksum, with 325 empty and 675 full answers |
| P20 | the oracle rejects corrupted schedules: truncated, duplicated, self-match, out of range, empty when a schedule exists, nonempty when none does, and a consecutive-days clash with the pair multiset unchanged |
| P21 | for `n >= 5` the arms return different schedules with the same validity/length encoding |
| P22 | the oracle agrees with its pair-exactness and no-consecutive components |

All 4,423 checks pass: `1000 cases: checksum
912114178, 4423 checks over 3 arms: 0
failures`. The checksum folds each encoding
as in the harness.

## Benchmarks


The bench runs the ★ arm generating the
`n = 50` schedule -- the size ceiling, 2450
matches -- 400 times. Each case runs the full
star arm, then validates the schedule and
checksums it match by match as `c = (c * 131
+ home * 64 + away) % 1000000007`; the sink
folds each case's `validity * 10000 + length`
and then its schedule checksum as `check =
(check * 131 + code) % 1000000007`.
Generation, validation and checksumming are
inside the timed region for every
implementation, and every mirror replicates
the star arm exactly, so the schedule checksum
pins the schedule itself, not just its
validity. Every implementation prints `400
cases: checksum 163503904`; that sink was
verified on the Kara bench source (`karac
check` and `karac __mir-run`), the Rust mirror
(`rustc -O`, and the overflow-checks twin),
the C mirror (`clang -O3`, with the rounds and
schedule kept in flat static arrays where the
other mirrors allocate a vector per case) and
the Python mirror. The Kara bench binary is
built and measured by the coordinator
(`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac
build --release`); the Go mirror is untested,
no Go toolchain.

BENCHTAB
