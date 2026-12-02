# 1947. Maximum Compatibility Score Sum

There is a survey that consists of `n` questions where each question's
answer is either `0` (no) or `1` (yes). The survey was given to `m`
students numbered from `0` to `m - 1` and `m` mentors numbered from `0`
to `m - 1`. The answers of the students are represented by a 2D integer
array `students` where `students[i]` is an integer array that contains
the answers of the `i`th student (0-indexed). The answers of the mentors
are represented by a 2D integer array `mentors` where `mentors[j]` is an
integer array that contains the answers of the `j`th mentor (0-indexed).
Each student will be assigned to one mentor, and each mentor will have
one student assigned to them. The compatibility score of a
student-mentor pair is the number of answers that are the same for both
the student and the mentor. For example, if the student's answers were
`[1, 0, 1]` and the mentor's answers were `[0, 0, 1]`, then their
compatibility score is 2 because only the second and the third answers
are the same. You are tasked with finding the optimal student-mentor
pairings to maximize the sum of the compatibility scores. Given
`students` and `mentors`, return the maximum compatibility score sum
that can be achieved.

```
students = [[1,1,0],[1,0,1],[0,0,1]], mentors = [[1,0,0],[0,0,1],[1,1,0]]  ->  8
students = [[0,0],[0,0],[0,0]], mentors = [[1,1],[1,1],[1,1]]              ->  0
```

**Constraints:** `m == students.length == mentors.length`, `n ==
students[i].length == mentors[j].length`, `1 <= m, n <= 8`;
`students[i][k]` and `mentors[j][k]` are `0` or `1`.

The arms are `fn max_compatibility_sum(students: Vec[Vec[i64]], mentors:
Vec[Vec[i64]]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `max_compatibility_sum.kara` ★ | every pair's score counted once; then `best[mask]`, over the masks of mentors taken, is the most the first `mask.count_ones()` students can score with them, each mask extended by the next student's mentor. O(2^m m + m^2 n) |
| `max_compatibility_sum_backtrack.kara` | every assignment tried by backtracking over the students, the mentors still free marked in a `Vec` of `bool`, each pair's score a `zip`, `filter` and `count`. O(m! + m^2 n) |
| `max_compatibility_sum_bits.kara` | each one's answers packed into the bits of an integer, so a pair's score is `n` less the ones of their `^`; the assignment searched top down, memoized in a `Map` by the mask of mentors taken. O(2^m m) |
| `max_compatibility_sum_permute.kara` | every order of the mentors walked with a hand-written `next_permutation`, student `i` given mentor `order[i]` and each order's score summed afresh. O(m! m n) |
| `max_compatibility_sum_solution.kara` | a Rust solution as LeetCode's Rust users write it (a score table, then a `dfs` on `Self` over the students with `&mut` used flags and best), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`8 0`); four
edges, one pair that agrees and one that does not, eight students who
are eight mentors reversed, and eight students who each say yes to one
question against eight mentors who each say no to one, so that every
pair but the two of the same question agrees on two (`1 0 64 16`); the
constraints' most, 20 random surveys of 8 students, 8 mentors and 8
questions folded to a checksum (`the most: 20 surveys of 8, checksum
754499251`); and 3000 random cases of 1 to 6 students and mentors and 1
to 6 questions (`3000 random cases: checksum 63285800`).
`max_compatibility_sum.py` mirrors the ★ arm, and its output is
byte-identical; Python's literal reading, every assignment tried with
`itertools.permutations`, agrees with it on every case. Every arm gives
the same output under `karac __mir-run`, `karac run`, `karac build` and
`karac __mir-llvm-run`.

The Mend loop: the ★, backtrack and permute arms and the harness check
clean as first written. The bits arm took two machine fixes, a
`.clone()` handed to a borrowing parameter dropped twice (W0300). The
Rust solution takes 35 fixes by `karac fix`'s count, and its diff is:
`struct Solution {}` added; `Vec<Vec<i32>>` to `Vec[Vec[i32]]`, and
`vec![vec![0; m]; m]` and `vec![false; m]` to `Vec.filled`; the helper's
`usize`, `&Vec<Vec<i32>>`, `&mut Vec<bool>` and `&mut i32` parameters to
`i64`, `ref Vec[Vec[i32]]`, `mut ref Vec[bool]` and `mut ref i32`, and
`Self::dfs(0, 0, &scores, &mut used, &mut ans)` to `Solution.dfs(0, 0,
scores, mut used, mut ans)`; `!` to `not`; and in the adapter,
`Vec<Vec<i32>>` to `Vec[Vec[i32]]`, `Solution::` to `Solution.` and the
`as i64` on the `i32` answer dropped. Every arm's output matches on the
first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every order of the mentors built as a list, the student at
each place given the mentor the order names there, each pair scoring the
answers they share, and the largest sum. It runs 2000 random cases drawn
as the harness's random ones are. Each arm meets six properties on each
case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the students and the mentors trading places |
| P3 | the students in reverse order and the mentors turned by one |
| P4 | every answer flipped, which keeps every pair's agreements |
| P5 | one more question, which everyone answers yes, adds `m` |
| P6 | the ★ arm's answer |

As first written, check refused its two closures, `flip` and `agree`,
for declaring their return types Rust's way, `|rows: Vec[Vec[i64]]| ->
Vec[Vec[i64]] { .. }` (E0001), and `karac fix` moves each type onto the
binding, `let flip: Fn(ref Vec[Vec[i64]]) -> Vec[Vec[i64]] = |rows:
Vec[Vec[i64]]| { .. }`, 4 fixes by its count. All 60,000 checks pass on
every arm: `2000 cases: checksum 165616482, 60000 checks over 5 arms: 0
failures`, under `karac __mir-run`, `karac run`, `karac build` and
`karac __mir-llvm-run`. Python, over the same cases, gives the same
checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash. One first
edit survived as equivalent, and the table holds the second edit tried
in its place: the bits arm's results memoized under the mask's low bit,
`mask & 1`, which only stops the memo from ever hitting, as mask 1 is
read once, before anything is written under it.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a mask's best overwritten by each way in, not the most | P1 1045, P3 758, P6 4180 |
| M2 | ★: the answers that differ counted | P1 1395, P5 2000, P6 5580 |
| M3 | backtrack: a mentor never freed again | P1 1057, P3 757, P6 1057 |
| M4 | backtrack: every pair's score one short | P1 1934, P5 285, P6 1934 |
| M5 | bits: a pair's score from their `&`, not their `^` | P1 1664, P4 1583, P5 2000, P6 1664 |
| M6 | bits: a memoized result read under the mask shifted right by one | P1 1151, P2 1117, P3 1154, P5 964, P6 1151 |
| M7 | permute: the last order's score kept, not the most | P1 1045, P3 758, P6 1045 |
| M8 | permute: each student given their own mentor in every order | P1 1057, P3 757, P6 1057 |
| M9 | solution: the last mentor never tried | P1 1934, P5 2000, P6 1934 |
| M10 | solution: the answers that differ counted | P1 1395, P5 2000, P6 1395 |

## Benchmarks

The bench draws ten surveys of 8 students, 8 mentors and 8 questions
once, and makes 50000 calls of the ★ arm, each on the survey the
checksum so far picks. Every implementation builds its score table and
its 256 masks afresh on each call: Rust and Go in `Vec`s and slices, C
its scores on the stack and its masks in a `calloc`'d table freed after
the call. Every implementation prints `50000 calls: checksum 31999556`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.25 s against Rust's 0.27 s (0.21 s with overflow checks
on), C's 0.23 s and Go's 1.0 s; Python takes 20.0 s.
