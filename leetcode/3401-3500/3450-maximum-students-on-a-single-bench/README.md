# 3450. Maximum Students on a Single Bench

Given a 2D integer array `students`, where
`students[i] = [student_id, bench_id]` says
student `student_id` is sitting on bench
`bench_id`, return the maximum number of
*unique* students sitting on any single bench.
If no students are present, return 0. A student
can appear multiple times on the same bench in
the input, but is counted only once per bench.

```
students = [[1,2],[2,2],[3,3],[1,3],[2,3]] -> 3
students = [[1,1],[2,1],[3,1],[4,2],[5,2]] -> 3
students = [[1,1],[1,1]]                   -> 1
students = []                              -> 0
```

In the first example bench 2 has students
`{1, 2}` and bench 3 has `{1, 2, 3}`, so the
maximum is 3; note student 1 counts on both
benches. In the third, the duplicate record
does not inflate bench 1's count.

**Constraints:** `0 <= students.length <= 100`;
`students[i] = [student_id, bench_id]`;
`1 <= student_id <= 100`;
`1 <= bench_id <= 100`.
Each arm is
`fn maximum_students_on_a_single_bench(
students: Vec[Vec[i64]]) -> i64`
(the solution arm as
`Solution.maximum_students_on_a_single_bench`;
the brute arm as
`maximum_students_on_a_single_bench_brute`).
All three arms in fact accept ids of any value
and any number of records, which the bench
workload relies on.

The whole problem is deduplication scoped per
bench: the pair `(student, bench)` is the unit
that must be counted once, not the student
alone (a student on two benches counts on
both) and not the record (a repeated record
counts once). Each arm below deduplicates that
pair by a different mechanism -- hashing,
sorting, and literal pairwise comparison -- and
then takes the largest per-bench distinct count.

## Approaches

| file | mechanism |
|---|---|
| `maximum_students_on_a_single_bench.kara` ★ | one pass: records are deduplicated as `(student, bench)` pairs in a `Set[(i64, i64)]`, and only a first occurrence increments its bench's counter in a `Map[i64, i64]` (`seen.insert(pair)` returning whether the pair was new is what gates the increment); the answer is `counts.values().max().unwrap_or(0)`. `O(n)` expected time, `O(n)` space |
| `maximum_students_on_a_single_bench_solution.kara` | the Solution template's arm: sort the records as `(bench, student)` pairs so each bench forms one contiguous block with duplicates adjacent, then scan once counting distinct students per block -- a pair equal to its predecessor is skipped, a new bench starts a run of 1, any other pair extends the run. `O(n log n)` time, `O(n)` space |
| `maximum_students_on_a_single_bench_brute.kara` | literal pairwise dedup: build the list of distinct records by comparing each record against every record kept so far, then for each distinct record count how many distinct records share its bench by scanning the whole list. No hashing, no sorting. `O(n^2)` time, `O(n)` space |
| `differential.kara` | the three arms against a literal oracle (below), nine more properties, and fixed example / duplicate / empty cases |

Idiomatic probing notes. The idioms this kata
wants all work as written, probed before use:
`Map[i64, Set[i64]]` with
`by_bench.entry(row[1]).or_insert(Set.new()).insert(row[0])`
and `by_bench.values().map(|s| s.len()).max().unwrap_or(0)`
(the grouping-by-bench phrasing; the star arm
uses the equivalent pair-set-plus-counters form
instead, which needs no per-bench set),
`Set[(i64, i64)]` with `insert` returning
whether the pair was newly inserted,
`*counts.entry(bench).or_insert(0) += 1`,
`counts.values().max().unwrap_or(0)` for the
empty case, and `Vec[(i64, i64)]` with
`pairs.sort()` ordering lexicographically by
bench then student, tuple equality, and
`pairs[i].0` field access in the solution arm.
No gaps found here. `karac fmt` is applied to
all five `.kara` files.

All three arms print the same 3 lines: the four
examples above plus a single record, one
student on three benches, duplicate records on
one bench, a student counted on two benches,
constraint-maximum ids (`[[100,100],[99,100],
[100,99]]`), all-distinct benches, four students
on one bench, a tie between two benches, and
duplicates only; a big case at the constraint
maximum of 100 records, record `i` equal to
`[1 + (i * 37) % 50, 1 + (i * 53) % 10]`, so
each of the 10 benches gets 10 records forming
5 duplicate pairs; and 2000 random cases from
the LCG (0..20 records, student 1..8, bench
1..5, so empty inputs, duplicate records and
students on several benches all occur). The
checksum folds each answer in as
`check = (check * 131 + got) % 1000000007`.

```
3 3 1 0 1 1 2 3 2 1 4 2 1
big case: 100 records, answer 5
2000 random cases: checksum 20397697
```

`maximum_students_on_a_single_bench.py`
mirrors the ★ arm (pair set plus per-bench
counters) and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and a literal oracle that shares no
machinery with them: for each record's bench it
counts the records on that bench whose
`(student, bench)` pair has no earlier
occurrence, by literal triple-loop comparison --
no hash set, no sorting, no deduplicated list.
So the star arm's pair-set counting, the
Solution arm's sorted runs and the brute arm's
pairwise dedup are all checked against the
definition, and against each other. 1500 random
cases from the LCG (0..14 records, student
1..6, bench 1..4), plus fixed example, single,
multi-bench, duplicate, constraint-maximum,
all-distinct, one-bench, tie and empty cases on
all three arms and the oracle before the loop.

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | bounds: at most one unique student per record, and 0 exactly for the empty input |
| P3 | duplicating every record changes nothing |
| P4 | reversing the record order changes nothing |
| P5 | appending a duplicate of the first record changes nothing |
| P6 | relabelling every student and bench by a constant shift changes nothing |
| P7 | splitting: the whole answers at least each half and at most the halves together |
| P8 | adding a brand-new student to one bench keeps the answer or raises it by one |
| P9 | forcing every record onto bench 1 answers the distinct-student count |
| P10 | dropping the second half can only lower the answer or keep it |

All 22,560 checks pass: `1500 cases: checksum
261876008, 22560 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer, as in
the harness.

## Benchmarks

The bench runs the ★ arm on 40 cases from the
LCG, each 4000..8000 records with student
1..5000 and bench 1..100 -- well past the
problem's 100-record constraint, so the hash
work is what is measured -- folding each answer
into the checksum. Every implementation prints
`40 queries: checksum 906392402`; that sink was
verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed
region for every implementation. The Kara, Rust
and Go mirrors build a heap row per record
(`Vec[Vec[i64]]` and its analogues) and hash
`(student, bench)` pairs; the C mirror instead
keeps records in one flat buffer of pairs, uses
a fixed open-addressing pair table, and counts
per bench in a small array indexed by bench id
(the workload bounds bench ids to 1..100), so
its time is not representation-matched with the
others.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load
average about 2.9 with sibling katas running,
so the medians are soft), one warmup run then
medians of 5 runs (Python median of 3): Kara
104 ms, Rust 96 ms, C 5.4 ms, Python 1.02 s.
The Go mirror is written but untested -- no Go
toolchain on this machine.
