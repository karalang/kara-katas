# 1920. Build Array from Permutation

Given a zero-based permutation `nums` (0-indexed), build an array `ans`
of the same length where `ans[i] = nums[nums[i]]` for each `0 <= i <
nums.length` and return it. A zero-based permutation `nums` is an array
of distinct integers from `0` to `nums.length - 1` (inclusive). Can you
solve it without using an extra space (i.e., O(1) memory)?

```
nums = [0,2,1,5,3,4]  ->  [0,1,2,4,5,3]
nums = [5,0,1,2,3,4]  ->  [4,5,0,1,2,3]
```

**Constraints:** `1 <= nums.length <= 1000`, `0 <= nums[i] <
nums.length`, the elements in `nums` are distinct.

The arms are `fn build_array(nums: Vec[i64]) -> Vec[i64]`, except the
in-place arm, which takes `nums: own Vec[i64]` and hands the same list
back.

## Approaches

| file | mechanism |
|---|---|
| `build_array.kara` ★ | each place's number looked up again as a place, `nums.iter().map(\|x\| nums[x]).collect()`. O(n) |
| `build_array_loop.kara` | a new list, sized once, pushed place by place. O(n) |
| `build_array_inplace.kara` | the follow-up's O(1) extra space: the list taken by `own`, each place holding its own number below `n` and its answer above it, as `n * answer + own`, and the answers divided out in a second pass. O(n) |
| `build_array_cycles.kara` | the permutation walked one cycle at a time, the answer at each place the place two steps on along its cycle. O(n) |
| `build_array_solution.kara` | a Rust solution as LeetCode's Rust users write it (`nums.iter().map(\|&i\| nums[i as usize]).collect()`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`[0, 1, 2,
4, 5, 3] [4, 5, 0, 1, 2, 3]`); five edges, one place, two places
swapped, places in order, places reversed, which is its own inverse, and
a cycle of three (`[0] [0, 1] [0, 1, 2, 3] [0, 1, 2, 3, 4] [2, 0, 1]`);
the constraints' most, 1000 places at random, in order, and each place
pointing at the next (`the most: 533335350 436778830 927286563`); and
3000 random permutations of 1 to 12 places (`3000 random cases: 903
whose square is in order, checksum 488634780`). The harness hands each
edge's list over with `into_iter()`, so the one harness serves the arm
that takes its list by `own` and the arms that borrow it.
`build_array.py` mirrors the ★ arm, and its output is byte-identical;
Python's literal reading, each inner place found by a scan, agrees with
it on 3000 more random permutations. Every arm gives the same output
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: every arm checks clean as first written. The Rust
solution takes 13 fixes by `karac fix`'s count, and its diff is: `struct
Solution {}` added; `Vec<i32>` to `Vec[i32]` twice; and `|&i|` to `|i|`;
in the harness, `Vec<i64>` to `Vec[i64]`, `|&x|` to `|x|` twice and
`Solution::` to `Solution.`. The solution takes `i32`s, so its harness
narrows the list and widens the answer back. Its `nums[i as usize]`
stays as written: an index cast to `usize` passes `karac check` with no
diagnostic, though an index is an `i64` and `usize` is for FFI only, and
`karac fix` rewrites such a cast only when a `usize` meets an `i64`
elsewhere (B-2026-12-02-215). Every arm's output matches on the first
run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: `ans[i] = nums[nums[i]]` for each place, the inner place
found by a scan for it rather than used as an index. It runs 2000 random
permutations of 1 to 12 places. Each arm meets six properties on each
case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the answer is itself a permutation of `0` to `n - 1` |
| P3 | the places renamed at random, `q[s[i]] = s[nums[i]]`, give the answer renamed the same way |
| P4 | the inverse permutation's answer is the answer's inverse |
| P5 | the answer commutes with the permutation, `ans[nums[i]] == nums[ans[i]]`, both being three steps along it |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 78481645, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried. P2 to P5 hold for any power of a permutation, so an
edit that answers `nums` itself or its cube is killed by P1 and P6
alone.

| | edit | failures by property |
|---|---|---|
| M1 | ★: each place's own number, not the one it points at | P1 1696, P6 6784 |
| M2 | ★: each place three steps on, not two | P1 1696, P6 6784 |
| M3 | loop: each place's own number pushed | P1 1696, P6 1696 |
| M4 | loop: the first place left out | P1 2000, P2 2000, P3 2000, P4 2000, P5 2000, P6 2000 |
| M5 | inplace: the remainder kept, not the quotient, so the list comes back as it came | P1 1696, P6 1696 |
| M6 | inplace: each place's own number overwritten by its answer | P1 1696, P2 1696, P3 1549, P4 1570, P5 1696, P6 1696 |
| M7 | cycles: each place's own number recorded | P1 1696, P6 1696 |
| M8 | cycles: no walk started at the last place | P1 343, P2 343, P3 449, P4 343, P5 194, P6 343 |
| M9 | solution: each place three steps on | P1 1696, P6 1696 |
| M10 | solution: the first place skipped | P1 2000, P2 2000, P3 2000, P4 2000, P5 2000, P6 2000 |

## Benchmarks

The bench builds 20 permutations of 1000 places, the constraints' most,
once, and makes 500000 calls of the ★ arm, each call's permutation drawn
from the checksum so far and its answer read at one place. Each call is
handed the list itself, not a copy, and allocates its answer: Rust's
`iter().map().collect()`, a loop into a `malloc`ed array in C, and a
`make`d slice in Go. It checks clean as first written. Every
implementation prints `500000 calls: checksum 790462719`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.82 s against Rust's 0.23 s (0.21 s with overflow checks
on), C's 0.16 s and Go's 2.2 s; Python takes 19.1 s. Kāra's `map` and
`collect` over a `Vec` run through the library's iterator adaptors:
written as a push loop over `nums.iter()`, the same call takes 0.32 s
against the `collect`'s 0.58 s in one run on the same machine, and under
callgrind about 10.5 instructions a place against 15, where checked Rust
takes 8.5 (B-2026-12-02-216). Go spends most of its time collecting the
500000 answers' garbage.
