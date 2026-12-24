# 3439. Reschedule Meetings for Maximum Free Time I

An event runs from time `0` to time `eventTime`.
Inside it sit `n` meetings: meeting `i` runs from
`startTime[i]` to `endTime[i]`, in order and
non-overlapping. At most `k` meetings may be
rescheduled -- moved to a new start time with the
same duration -- keeping the relative order,
staying non-overlapping and inside
`[0, eventTime]`. Return the longest continuous
period of free time that can be obtained.

```
eventTime = 5,  k = 1, startTime = [1, 3],    endTime = [2, 5]    -> 2
eventTime = 10, k = 1, startTime = [0, 2, 9], endTime = [1, 4, 10] -> 6
eventTime = 5,  k = 2, startTime = [0,1,2,3,4], endTime = [1,2,3,4,5] -> 0
```

In the first example moving `[1, 2]` to `[2, 3]`
frees `[0, 2]`. In the second, moving `[2, 4]` to
`[1, 3]` frees `[3, 9]`, of length 6. In the
third the meetings already fill the event, so no
free time exists however they are moved.

**Constraints:** `1 <= eventTime <= 10^9`;
`n == startTime.length == endTime.length`;
`2 <= n <= 10^5`; `1 <= k <= n`;
`0 <= startTime[i] < endTime[i] <= eventTime`;
`endTime[i] <= startTime[i + 1]`. Each arm is
`fn reschedule_meetings_for_maximum_free_time_i(
event_time: i64, k: i64, start_time: Vec[i64],
end_time: Vec[i64]) -> i64` (the solution arm as
`Solution.reschedule_meetings_for_maximum_free_time_i`;
the brute arm as
`reschedule_meetings_for_maximum_free_time_i_brute`).
Outside the constraints all three arms clamp `k`
to `0..n`, so `k <= 0` answers the largest single
gap, `k >= n` the total free time, a single
meeting can be pushed to either end, and an empty
meeting list answers the whole event.

The key observation is that the meetings leave
`n + 1` free gaps -- before the first, between
consecutive meetings, and after the last -- and
the answer is the maximum sum of `k + 1`
consecutive gaps. Packing a block of at most `k`
consecutive meetings against one neighbour merges
the `k + 1` gaps around and inside the block into
one free stretch of exactly that sum. Nothing
beats the best such sum: in any schedule the
longest free stretch is bounded by two unmoved
meetings (or the event ends), every meeting
originally between those bounds was moved -- at
most `k` of them -- and the stretch equals the
sum of the gaps between the bounds, a sum of at
most `k + 1` consecutive gaps, hence at most the
best `k + 1`-window sum since gaps are
non-negative.

## Approaches

| file | mechanism |
|---|---|
| `reschedule_meetings_for_maximum_free_time_i.kara` ★ | build the `n + 1` gaps, then one running sliding-window sum over windows of `k + 1` gaps: seed the first window, then add the entering gap and subtract the leaving one. `O(n)` time, `O(n)` space for the gaps |
| `reschedule_meetings_for_maximum_free_time_i_solution.kara` | the Solution template's arm: prefix sums of the gaps built with `scan`, so each window sum is the subtraction `prefix[i + k + 1] - prefix[i]`, maximised over the window starts with an iterator chain. `O(n)` time and space |
| `reschedule_meetings_for_maximum_free_time_i_brute.kara` | literal block packing, no gaps array: for every block of at most `k` consecutive meetings, pack it against its left neighbour (or time 0) and measure the free stretch to the next unmoved meeting (or `eventTime`); the empty block measures each single gap. The expansion carries the block's total duration, so `O(n * k)` |
| `differential.kara` | the three arms against a literal subset oracle (below), fifteen more properties, and fixed example / `k = 0` / `k > n` / single / empty / packed cases |

Idiomatic probing notes. The one-chain spelling
`gaps.windows(k + 1).iter().map(|w| w.iter().sum())
.max().unwrap_or(0)` checks and runs as written
(probed, as does the `.into_iter()` spelling), but
it re-sums every window from scratch, so it is
`O(n * k)`; the star arm therefore keeps a running
window sum instead, and the solution arm gets the
same `O(n)` bound through prefix sums. `scan`
takes the running sum by value and returns
`Some((next_state, item))`, as in kata 3427; there
is no `accumulate` and no Rust-style in-place
`*acc += *x` scan. `k.max(0).min(n)` clamps as
written, `Vec` equality and `clone()` check as
written (the differential sorts a cloned gaps
vector for the largest-gaps bound), and a tuple
`(starts, ends)` returned by a helper reads back
with `.0` / `.1`. No language gap was hit: every
idiom tried either worked as written or, for the
`windows` chain, worked but cost too much, which
is a complexity choice rather than a missing
feature.

All three arms print the same 3 lines: the
examples above plus `k = 0`, `k = n`, `k > n`, a
single meeting, no meetings, a fully packed
event, touching meetings with the free time at
the end, large end gaps, a large middle gap and
a `k = 2` case; a big case of 10000 meetings with
gap `(7i) mod 5` before meeting `i`, duration
`1 + (3i) mod 4`, a trailing gap of 3 and
`k = 100`; and 2000 random cases from the LCG
(2..12 meetings, a gap of 0..5 before each,
durations 1..5, a trailing gap of 0..5 and `k` in
`1..n`), folded into the checksum as
`check = (check * 131 + got) % 1000000007`.

```
2 | 6 | 0 | 3 | 7 | 7 | 8 | 7 | 0 | 4 | 58 | 8 | 5
big case: n=10000, k=100, answer 204
2000 random cases: checksum 386013834
```

`reschedule_meetings_for_maximum_free_time_i.py`
mirrors the ★ arm (gaps plus a running
sliding-window sum) and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and a literal oracle: every subset of at
most `k` meetings to move is enumerated, the
unmoved meetings split the event into segments,
each segment holds one block of moved meetings
(order is preserved), and packing that block
against the segment's left bound leaves a free
stretch of segment length minus block duration,
which no placement inside the segment can beat.
No arm enumerates subsets: the star slides a
window over the gaps, the solution differences
prefix sums, and the brute packs one contiguous
block at a time -- so the oracle also checks that
one block always suffices. 1500 random cases from
the LCG (0..8 meetings, gaps 0..3, durations
1..3, a trailing gap of 0..3 and `k` in `0..n + 1`,
so the empty list, `k = 0` and `k > n` all occur),
plus fixed example, `k = 0`, `k > n`, single,
empty and packed cases on all three arms and the
oracle before the loop.

| | property |
|---|---|
| P1 | the three arms equal the subset oracle |
| P2 | bounds: at least the largest original gap, at most the total free time |
| P3 | `k = 0` answers the largest single gap |
| P4 | `k >= n` answers the total free time |
| P5 | one more move never hurts |
| P6 | one more move gains at most the largest gap |
| P7 | scaling every time by 3 scales the answer by 3 |
| P8 | mirroring the timeline changes nothing |
| P9 | padding the end by 4 gains between 0 and 4 |
| P10 | the answer is at most the sum of the `k + 1` largest gaps |
| P11 | partitioning the gaps into blocks of `k + 1`, some block holds at least the average share of the free time |
| P12 | doubling the move budget at most doubles the answer |
| P13 | shrinking the first meeting by 1 gains between 0 and 1 |
| P14 | splitting the first meeting into two touching halves never helps at the same `k` |
| P15 | negative `k` clamps to `k = 0`, and the arms agree with each other |

All 28,532 checks pass: `1500 cases: checksum
587734395, 28532 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer as in
the harness.

## Benchmarks

The bench runs the ★ arm on 200 queries from the
LCG, each with 20000 meetings: one draw per
meeting gives a gap of `r mod 6` and a duration
of `1 + (r / 6) mod 5`, then a trailing gap of
0..5 and `k` in `1..n`, folding each answer into
the checksum. Every implementation prints
`200 queries: checksum 905065320`; that sink was
verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed
region for every implementation.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load
average about 0.9-1.3 with sibling katas
running, so the medians are soft), one warmup run
then medians of 5 runs (Python median of 3):
Kara 31 ms, Rust 76 ms, C 46 ms,
Python 3.20 s.
The Go mirror is written but untested -- no Go
toolchain on this machine.
