# 1944. Number of Visible People in a Queue

There are `n` people standing in a queue, and they numbered from `0` to
`n - 1` in left to right order. You are given an array `heights` of
distinct integers where `heights[i]` represents the height of the `i`th
person. A person can see another person to their right in the queue if
everybody in between is shorter than both of them. More formally, the
`i`th person can see the `j`th person if `i < j` and `min(heights[i],
heights[j]) > max(heights[i+1], heights[i+2], ..., heights[j-1])`.
Return an array `answer` of length `n` where `answer[i]` is the number
of people the `i`th person can see to their right in the queue.

```
heights = [10,6,8,5,11,9]  ->  [3,1,2,1,1,0]
heights = [5,1,2,3,10]     ->  [4,1,1,1,0]
```

**Constraints:** `n == heights.length`, `1 <= n <= 10^5`, `1 <=
heights[i] <= 10^5`; all the values of `heights` are unique.

The arms are `fn can_see_persons_count(heights: Vec[i64]) -> Vec[i64]`.

## Approaches

| file | mechanism |
|---|---|
| `can_see_persons_count.kara` ★ | the queue walked from the right with a stack of the people still in view, tallest at the bottom: each person sees everyone shorter they pop, and then the first taller one left on the stack, if any. O(n) |
| `can_see_persons_count_left.kara` | the queue walked from the left with a stack of indexes: a newcomer is seen by everyone shorter on the stack, who then see no further and leave it, and by the first taller one left. O(n) |
| `can_see_persons_count_chain.kara` | each person's next taller to the right found once with a stack; then the people `i` sees are `i + 1` and the chain of next-taller jumps from it, up to the first one taller than `i`. O(n) |
| `can_see_persons_count_fold.kara` | the ★ stack carried by a `map` over the queue reversed, its closure popping and pushing the stack it captures, and the counts reversed back into place. O(n) |
| `can_see_persons_count_solution.kara` | a Rust solution as LeetCode's Rust users write it (a stack of heights walked from the right with `while let Some(&top) = stack.last()`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`[3, 1, 2,
1, 1, 0] [4, 1, 1, 1, 0]`); five edges, one person, two with the taller
first, rising, falling, and a short one between two tall (`[0] [1, 0]
[1, 1, 0] [1, 1, 0] [2, 1, 0]`); the constraints' most, 10^5 people as a
shuffle of the heights 1 to 10^5, rising, and falling, each folded to a
checksum (`the most: 554312086 923835887 923835887`); and 3000 random
cases of 1 to 8 people of distinct heights up to 20 (`3000 random cases:
checksum 791413928`). `can_see_persons_count.py` mirrors the ★ arm, and
its output is byte-identical; Python's literal reading, each pair
compared against the tallest between them, agrees with it on every case.
Every arm gives the same output under `karac __mir-run`, `karac run`,
`karac build` and `karac __mir-llvm-run`.

The Mend loop: the four Kāra arms and the harness check clean as first
written, the fold arm's closure writing the stack it captures. The Rust
solution takes 12 fixes by `karac fix`'s count, and its diff is: `struct
Solution {}` added; `Vec<i32>` to `Vec[i32]`, `vec![0; n]` to
`Vec.filled(n, 0)` and `Vec::new()` to `Vec.new()`; `while let
Some(&top) = stack.last()` to `while let Some(top) =
stack.last().cloned()`; and `!` to `not`. Every arm's output matches on
the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: person `i` sees person `j` to the right when everybody
between them is shorter than both. It runs 2000 random cases drawn as
the harness's random ones are. Each arm meets six properties on each
case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | every height moved by one rising map, `3h + 1`, which keeps every comparison, gives the same answer |
| P3 | everyone but the last sees at least the next, nobody more than all to their right, and the last nobody |
| P4 | someone taller than all put at the front changes nothing behind them, and sees exactly the running maxima of the rest |
| P5 | the queue reversed has as many pairs who see each other |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 143861423,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the first taller one counted only when there is none | P1 2000, P3 2000, P4 2000, P5 1378, P6 8000 |
| M2 | ★: the shorter people popped not counted | P1 1556, P3 1311, P4 2000, P5 1378, P6 6224 |
| M3 | left: the newcomer credited to the bottom of the stack, not the top | P1 876, P3 584, P4 1556, P6 876 |
| M4 | left: the shorter people popped not credited | P1 1560, P3 1560, P5 1378, P6 1560 |
| M5 | chain: the walk stopped at the first shorter one, not taller | P1 1308, P4 1311, P5 1064, P6 1308 |
| M6 | chain: every next person walked, not the next-taller jumps | P1 876, P4 1556, P5 1113, P6 876 |
| M7 | fold: the taller people popped, not the shorter | P1 1375, P4 1311, P6 1375 |
| M8 | fold: the counts left in reverse order | P1 1741, P3 1741, P4 2000, P6 1741 |
| M9 | solution: the taller people popped, not the shorter | P1 1375, P4 1311, P6 1375 |
| M10 | solution: the first taller one counted only with two left on the stack | P1 1560, P3 1560, P5 1116, P6 1560 |

## Benchmarks

The bench builds ten queues of 10^5 people, shuffles of the heights 1 to
10^5, once, and makes 200 calls of the ★ arm, each on the queue the
checksum so far picks. Every implementation keeps the same stack of
heights. Every implementation prints `200 calls: checksum 28559768`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.36 s against Rust's 0.34 s (0.34 s with overflow checks
on), C's 0.33 s and Go's 0.47 s; Python takes 10.0 s.
