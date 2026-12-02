# 2933. High-Access Employees

You are given a 2D **0-indexed** array of strings, `access_times`, with
size `n`. For each `i`, `access_times[i][0]` is the name of an employee
and `access_times[i][1]` is the time of one of their accesses, written
as four digits in 24-hour format, such as `"0800"` or `"2250"`. All
entries are within the same day.

An employee is **high-access** if they accessed the system three or
more times within a one-hour period. Times exactly one hour apart are
not in the same period (`"0815"` and `"0915"`), and the start and end of
the day are not either (`"0005"` and `"2350"`).

Return *a list that contains the names of high-access employees*, in
any order.

```
[["a","0549"],["b","0457"],["a","0532"],["a","0621"],["b","0540"]]   ->  ["a"]
[["d","0002"],["c","0808"],["c","0829"],["e","0215"],["d","1508"],
 ["d","1444"],["d","1410"],["c","0809"]]                              ->  ["c","d"]
[["cd","1025"],["ab","1025"],["cd","1046"],["cd","1055"],["ab","1124"],
 ["ab","1120"]]                                                       ->  ["ab","cd"]
```

**Constraints:** `1 <= access_times.length <= 100`; names are 1 to 10
lowercase letters; times are `"0000"` to `"2359"`.

The answer's order is free, and two arms gather the names in a `Map`,
whose walk order is random per process. The harness and the
differential sort every answer before they print or compare it.

## Approaches

| file | mechanism |
|---|---|
| `access.kara` ★ | each time read with `i64.parse` as minutes after midnight and grouped by name in a `Map` through `entry(..).or_insert(..)`; each name's minutes sorted in place over `iter_mut`, and the name is high-access when some three consecutive accesses span less than 60 minutes. O(n log n) |
| `access_sorted.kara` | one sort: every record as a `(name, minute)` tuple, sorted, so each name's accesses sit together in time order; a record whose second-before has the same name and is less than 60 minutes earlier marks the name once. O(n log n) |
| `access_window.kara` | a `SortedMap` from name to times, so the names come out in order, and each name's sorted times pushed through a `VecDeque` that drops every time 60 or more minutes before the newest; three in the window is a high-access hour. O(n log n) |
| `access_clock.kara` | a clock face per name: 1440 minute counts made prefix sums, and every hour that starts at a minute of the day asked how many accesses it holds. O(n + names * 1440) |
| `access_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `HashMap<String, Vec<i32>>` filled through `entry(..).or_insert_with(Vec::new)`, each time parsed with `parse::<i32>()`, each list sorted and searched with `windows(3)`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 2 lines: LeetCode's three examples, sorted;
then the count of names found and a checksum of every sorted answer
over 5000 random logs of 1 to 100 records over 1 to 8 names of 1 to 3
letters, the times drawn over a day, an hour or ten minutes.
`access.py` mirrors the ★ arm and its output is byte-identical.

```
[a] [c, d] [ab, cd]
5000 random logs: 14049 names found, checksum 697325636
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: a name is high-access when some three of its records,
any three, lie within one hour, the latest less than 60 minutes after
the earliest. It draws 1800 random logs of 1 to 12 records over 1 to 3
names of 1 or 2 letters, the times drawn over a day, two hours or half
an hour, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the records listed in reverse: the same names |
| P3 | every time 7 minutes later, when the day allows it: the same names |
| P4 | every name with an `x` put in front: the same names, each with its `x` |
| P5 | every name found has at least three records, and none is found twice |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1800 logs, 1224 names found: checksum
876023302, 54000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python search over the same logs gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: two accesses within an hour enough | P1 286, P6 286 |
| M2 | ★: a time read as the number HHMM | P1 154, P3 59, P6 154 |
| M3 | sorted: the record before compared for the name | P1 408, P5 221, P6 408 |
| M4 | sorted: the minutes past the hour dropped | P1 187, P3 100, P6 187 |
| M5 | window: two in the window enough | P1 622, P5 295, P6 622 |
| M6 | window: the times left unsorted | P1 362, P2 255, P6 362 |
| M7 | clock: two in an hour enough | P1 622, P5 295, P6 622 |
| M8 | clock: accesses in one minute counted once | P1 24, P6 24 |
| M9 | solution: the window's first two compared | P1 281, P6 281 |
| M10 | solution: the times left unsorted | P1 408, P2 212, P6 408 |

## Benchmarks

The bench draws 20000 logs of 100 records, LeetCode's most, over 10
names of 1 to 10 letters, half with the times over a day and half over
an hour, all first, then answers each 5 times by the ★ arm in all five
languages. The count of names found and the total of their lengths go
into the checksum, which needs no order. The C mirror groups the names
through its own open-addressing hash table. Every implementation prints
`20000 logs of 100, 5 rounds: 692640 names found, checksum 179992759`.

BENCHTAB

## Verification

All five arms print the same output as `access.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The sorted arm skipped a name it had just pushed with `high.last() !=
Some(name.clone())`. The check refused the comparison (E0208): `last`
gives an `Option[ref String]`, a view, and the other side owns its
`String`. The message named `.cloned()`, and the fix wrote
`high.last().cloned() != Some(name.clone())`. The harness first built
its random names with `collect::[Vec[String]]().join("")`, a turbofish
in Kāra's brackets, which the check refused (E0001), naming
`Vec[String].from_iter(it)`; a loop of `name.push(..)` replaced it. The other arms checked
clean as written.

LeetCode's Rust template took 28 `karac fix` edits in one run, the
wrapper included. `use std::collections::HashMap;` was deleted and
`HashMap` became `Map`; `Vec<..>` became `Vec[..]` and `vec![]`
`Vec.new()`; `a[1].parse::<i32>()` became `i32.parse(a[1])`;
`or_insert_with(Vec::new)` took `Vec.new`; `.windows(3)` took an
`.into_iter()` before `.any(..)`; `struct Solution {}` came for the
`impl`, and `Solution::` took `.`. The loop `for (name, mut times) in
map`, which pushes `name` into the result, came out as `for (name,
times) in map.into_iter() { let mut times = times.clone(); ..`: the
`.clone()` was added while the walk still borrowed and was left behind
when a later edit made it owning, so each list is copied for nothing.
That is kara `B-2026-12-02-208`; the template keeps the fix's output as
written.
