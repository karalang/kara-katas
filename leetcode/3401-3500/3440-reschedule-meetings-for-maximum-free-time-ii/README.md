# 3440. Reschedule Meetings for Maximum Free Time II

An event runs from time `0` to `eventTime`, with
`n` non-overlapping meetings, meeting `i` occupying
`[startTime[i], endTime[i]]` in time order. You may
reschedule at most one meeting: move it to any
other start time, keeping its duration, staying
inside `[0, eventTime]` and not overlapping any
other meeting. Unlike the first version of the
problem, the relative order of the meetings may
change. Return the longest continuous period of
free time achievable.

```
eventTime = 5,  startTime = [1,3],       endTime = [2,5]       -> 2
eventTime = 10, startTime = [0,7,9],     endTime = [1,8,10]    -> 7
eventTime = 10, startTime = [0,3,7,9],   endTime = [1,4,8,10]  -> 6
eventTime = 5,  startTime = [0,1,2,3,4], endTime = [1,2,3,4,5] -> 0
```

In the first example moving `[1,2]` to `[2,3]`
frees `[0,2]`. In the second, moving `[0,1]` to
`[8,9]` frees `[0,7]`. In the third, moving
`[3,4]` to `[8,9]` frees `[1,7]`. In the fourth
the meetings fill the whole event, so nothing is
ever free.

**Constraints:** `1 <= eventTime <= 10^9`;
`n == startTime.length == endTime.length`;
`2 <= n <= 10^5`; `0 <= startTime[i] < endTime[i]
<= eventTime`; `endTime[i] <= startTime[i + 1]`.
Each arm is
`fn reschedule_meetings_for_maximum_free_time_ii(
event_time: i64, start_time: Vec[i64],
end_time: Vec[i64]) -> i64` (the solution arm as
`Solution.reschedule_meetings_for_maximum_free_time_ii`;
the brute arm as
`reschedule_meetings_for_maximum_free_time_ii_brute`).
The empty list and a single meeting (both outside
the constraints) are still answered sensibly on
all three arms: the whole event is free with no
meetings, and a lone meeting can always be moved
to an end, freeing `eventTime - duration`.

The key observation is to think in gaps. With `n`
meetings there are `n + 1` free gaps: before the
first meeting, between consecutive meetings, and
after the last. Removing meeting `i` merges its
two neighbouring gaps and its own span into one
free stretch of `gaps[i] + duration + gaps[i + 1]`.
If the meeting fits into some other gap, that
whole merged stretch stays free. If it fits
nowhere else, it has to go back into the merged
stretch, and the best it can leave there is the
two neighbouring gaps joined, `gaps[i] +
gaps[i + 1]` (put it flush against one side). So
the whole problem reduces to: for each meeting,
is there a gap other than its two neighbours at
least as long as its duration? Moving nothing is
also allowed, so the largest existing gap is a
floor for the answer. The three arms are three
ways of answering that question: keep the three
largest gaps, scan the other gaps per meeting, or
ignore the gap arithmetic and literally try every
placement.

## Approaches

| file | mechanism |
|---|---|
| `reschedule_meetings_for_maximum_free_time_ii.kara` ★ | gaps plus the three largest gaps: one pass builds the `n + 1` gaps, a second keeps the three largest as `(size, index)` pairs (push each gap in, sort the at-most-four pairs, drop the smallest), and then each meeting is scored in O(1) -- at most two of the three largest gaps are its neighbours, so if any of the three is a non-neighbour at least its duration long, it fits elsewhere and the full merged stretch counts, otherwise the merged stretch minus its duration. `O(n)` time, `O(n)` space for the gaps |
| `reschedule_meetings_for_maximum_free_time_ii_solution.kara` | the Solution template's arm: the same gaps and merged-stretch scoring, but the fits-elsewhere question is answered per meeting by scanning every gap and skipping its two neighbours, with no largest-gaps precomputation. `O(n^2)` time, `O(n)` space |
| `reschedule_meetings_for_maximum_free_time_ii_brute.kara` | literal placements: moving nothing is one candidate; for each meeting, remove it, take each free interval of the remaining meetings, and if the meeting fits, put it flush against each end of the interval in turn, rebuild the full meeting list, sort it, and measure the longest free stretch directly. Flush against an end is enough, since sliding a placement inside its interval only splits the leftover free time into two pieces, neither longer than the single piece an end placement leaves. `O(n^3)` time |
| `differential.kara` | the three arms against a literal placement oracle (below), eight more properties, and fixed example / single / empty / exact-fit / packed cases |

Idiomatic probing notes. `(size, index)` pairs
sort lexicographically as written, so keeping the
three largest gaps is a push, a `sort()` of the
at-most-four pairs, and a `remove(0)` whenever a
fourth arrives (probed). Iterating the resulting
`Vec[(i64, i64)]` destructures each pair by copy:
spelling the comparison with `*size` / `*index`
draws error E0209 ("a `i64` is copied, so drop the
`*`", probed), so the arms use the bare names --
while iterating a plain `Vec[i64]` of gaps does
yield references, and the solution arm's largest-
gap scan keeps its `*g`. In the differential,
destructuring a `Vec` of fixed cases the same way
made both the `*event` / `*want` spellings an
E0209 error and `starts.clone()` / `ends.clone()`
a `redundant_clone` warning, since a bare parameter
borrows; the fixed-case loop passes the values
directly. `karac fmt` is applied to all five
`.kara` files.

All three arms print the same 3 lines: the four
examples above plus a single meeting
(`10, [3], [5]`), the empty schedule (`7, [], []`),
`10, [0,2,9], [1,3,10]` (the middle meeting fits
nowhere else), `20, [0,5,15], [4,6,16]` (every
meeting fits somewhere else), an exact fit
(`10, [2,6], [4,7]`), a packed block with a
trailing gap (`10, [0,2,4], [2,4,6]`), a large
untouched gap (`30, [0,20], [1,21]`) and a meeting
too long for every other gap (`12, [3,7],
[6,10]`); a big case of 250 meetings with gap
`(i * 7) % 11` before meeting `i`, duration
`1 + (i * 13) % 7` and a trailing gap of 5; and
2000 random cases from the LCG (2..9 meetings, a
gap of 0..5 before each, durations 1..5, a
trailing gap of 0..5, so packed meetings, exact
fits and meetings too long for every other gap
all occur). The checksum folds each answer in as
`check = (check * 131 + got) % 1000000007`.

```
2 7 6 0 8 7 7 14 6 4 28 6
big case: event 2260, answer 23
2000 random cases: checksum 762919223
```

`reschedule_meetings_for_maximum_free_time_ii.py`
mirrors the ★ arm (gaps plus the three largest
gaps) and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: moving nothing is one
candidate, and for each meeting the oracle tries
every integer start time in the event, keeps the
placements that overlap no other meeting, rebuilds
the full meeting list, sorts it, and measures the
longest free stretch directly. An optimal
placement can always be slid flush against a
neighbour or an event end, so an integer optimum
exists and enumerating integer starts loses
nothing. No arm enumerates placements this way:
the star keeps the three largest gaps, the
solution scans the other gaps, and the brute tries
only the ends of each free interval of the
remaining meetings. 1500 random cases from the LCG
(the same generation as the harness), plus fixed
example, single-meeting, empty, exact-fit, packed
and too-long cases on all three arms and the
oracle before the loop.

| | property |
|---|---|
| P1 | the three arms equal the placement oracle |
| P2 | bounds: at least the largest gap, at most the total free time and the event length |
| P3 | mirroring the schedule in time changes nothing |
| P4 | scaling every time by 3 scales the answer by 3 |
| P5 | lengthening the event by 5 cannot hurt, and cannot help by more than 5 |
| P6 | meetings packed end to end filling the event answer 0 |
| P7 | a single unit meeting answers `event - 1` |
| P8 | removing the first meeting cannot decrease the answer |
| P9 | the arms agree |

All 22,536 checks pass: `1500 cases: checksum
426890603, 22536 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer, as in
the harness.

## Benchmarks

The bench runs the ★ arm on 200 schedules from
the LCG, each with 8000..12000 meetings, a gap of
0..9 before each meeting, durations 1..10 and a
trailing gap of 0..9, folding each answer into
the checksum. Every implementation prints
`200 queries: checksum 252598069`; that sink was
verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed
region for every implementation.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load
average about 1.3 with sibling katas running, so
the medians are soft), one warmup run then
medians of 5 runs (Python median of 3): Kara
115 ms, Rust 153 ms, C 81 ms, Python 4.16 s.
The Go mirror is written but untested -- no Go
toolchain on this machine.
