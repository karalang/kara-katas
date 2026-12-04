# 3310. Remove Methods From Project

You are maintaining a project with `n` methods numbered from 0 to `n -
1`, given `invocations[i] = [a, b]` meaning method `a` invokes method
`b`. Method `k` has a known bug, so it and every method it invokes,
directly or indirectly, is suspicious. A group of suspicious methods
can be removed only if no method outside the group invokes a method in
it. Return the methods that remain after removing all the suspicious
methods if you can, in any order; if they cannot be removed, return
every method.

```
n = 4, k = 1, invocations = [[1,2],[0,1],[3,2]]        ->  [0,1,2,3]
n = 5, k = 0, invocations = [[1,2],[0,2],[0,1],[3,4]]  ->  [3,4]
n = 3, k = 2, invocations = [[1,2],[0,1],[2,0]]        ->  []
```

**Constraints:** `1 <= n <= 10^5`, `0 <= k <= n - 1`, `0 <=
invocations.length <= 2 * 10^5`, `invocations[i] = [a, b]` with `a !=
b`, and no invocation appears twice.

## Approaches

| file | mechanism |
|---|---|
| `methods.kara` ★ | breadth-first from `k` with a `VecDeque` over call lists in a `Vec[Vec[i64]]`, marking the suspicious methods; then one pass over the invocations for a call into them from outside. O(n + m) |
| `methods_stack.kara` | depth-first from `k` with an explicit `Vec` stack, so a chain of 10^5 calls costs no recursion; the crossing found with `.any(..)`. O(n + m) |
| `methods_flat.kara` | the call graph in compressed rows: a count per method, prefix sums as row starts, one flat array of callees filled by a cursor per row, and the queue an array with a head index. O(n + m) |
| `methods_levels.kara` | level by level with sets: a `Map[i64, Vec[i64]]` of calls, a `Set` of the methods reached, and a frontier of the ones reached last. O((n + m) log n) at worst |
| `methods_solution.kara` | a Rust solution as LeetCode's Rust users write it: `vec![vec![]; n]`, a `VecDeque` of `usize`, `for &v in &g[u]`, and `(0..n as i32).filter(..)`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 6 lines: LeetCode's three examples and one
more (a lone method), sorted, one per line; then 100000 methods, the
constraints' most, as a chain from `k = 0` that goes whole, the same
chain cut before 70000 with `k = 70000`, whose tail goes, and 100000
random invocations, where something calls in; then 2000 random projects
of 1 to 12 methods with up to 15 distinct invocations, folded into a
count and a checksum of what is left. `methods.py` mirrors the ★ arm,
and its output is byte-identical.

```
[0, 1, 2, 3]
[3, 4]
[]
[]
0 left, sum 0; 70000 left, sum 2449965000; 100000 left, sum 4999950000
2000 random projects: 10574 methods left, checksum 851416883
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: `k` marked suspicious, then passes over the invocations
that mark the callee of every suspicious caller, until a pass marks
nothing new; the group goes only if no invocation from outside it lands
inside it. It draws 2000 random projects of 1 to 12 methods with up to
15 distinct invocations and no self-calls, all before any arm answers,
and compares each arm's answer sorted.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | each method from 0 to `n - 1` at most once, `k` only when all `n` remain |
| P3 | the invocations in reverse order: the same methods |
| P4 | no invocations at all: every method but `k` |
| P5 | methods removed and some left: an invocation from the first one left into `k` keeps all `n` |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 projects, 10055 methods left: checksum 95640023, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same projects, the suspicious methods found by
recursion over the invocations, gives the same count and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: callees marked but not walked on, so only k's own calls count | P1 318, P6 318 |
| M2 | ★: the call from outside never checked | P1 819, P5 1401, P6 819 |
| M3 | stack: a callee pushed only once it is already marked | P1 679, P6 679 |
| M4 | stack: the crossing tested from inside out | P1 819, P5 1401, P6 819 |
| M5 | flat: each method's last call left out of its row | P1 562, P3 157, P6 562 |
| M6 | flat: k kept among the methods left | P1 1181, P2 551, P4 2000, P5 463, P6 1181 |
| M7 | levels: the walk stops after k's own calls | P1 318, P6 318 |
| M8 | levels: every method but k left | P1 551, P5 475, P6 551 |
| M9 | solution: a call from outside answered with no methods | P1 819, P5 582, P6 819 |
| M10 | solution: method 0 never left | P1 436, P4 1455, P6 436 |

## Benchmarks

The bench runs the ★ arm on 6 projects of 100000 methods, the
constraints' most, in groups of 8 that call only forward within the
group, with 100000 distinct invocations, each asked about 8 methods
`k`, all drawn before any is answered, in all five languages. Every
implementation prints `6 projects of 100000 methods, 8 questions each:
4799991 methods left, checksum 280645114`. The walk from `k` stays
inside its group, so the time is mostly building the call lists and the
pass over the invocations, once per question.

BENCHTAB

## Verification

All five arms print the same output as `methods.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

Three arms of my own checked clean as written: `Vec.filled(n,
Vec.new())` grown with `calls[edge[0]].push(..)`, `while let Some(m) =
stack.pop()` with `continue`, `.any(|edge| ..)` over a `ref
Vec[Vec[i64]]`, a range `start[at]..start[at + 1]` over prefix sums, a
`Map[i64, Vec[i64]]` pushed into through `calls[edge[0]]`, and `if
reached.insert(c)` using the `bool` that `insert` returns.

The ★ arm took one fix from `karac fix`. It was written with
`Deque[i64]` and `Deque.new()`, which were refused E0104 as an
undefined type, "did you mean 'VecDeque'?", and the fix wrote
`VecDeque` at both places. The name was my mistake.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 38 fixes; a second run found nothing left. `use
std::collections::VecDeque;` gave way to `struct Solution {}`;
`Vec<Vec<i32>>` became `Vec[Vec[i32]]`; `let n = n as usize;` became
`n as i64`; `vec![vec![]; n]` and `vec![false; n]` became
`Vec.filled(..)`; `for e in &invocations` and `for &v in &g[u]` became
`for .. in ref ..`; the `as usize` casts inside the index brackets were
dropped; `VecDeque::new()` became `VecDeque.new()`; `!` and `&&` became
`not` and `and`; `|&i|` lost its `&`; and in the glue `&Vec<Vec<i64>>`
became `ref Vec[Vec[i64]]`, `|&x|` lost its `&` and `Solution::` became
`Solution.`. `g[e[0]].push(e[1] as usize)` and `q.push_back(k as
usize)` passed as written and drew no `usize_outside_ffi` warning,
though they make the queue and the call lists hold `usize`; that is
noted for review rather than changed by hand.
