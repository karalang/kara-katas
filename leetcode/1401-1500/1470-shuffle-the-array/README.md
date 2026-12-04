# 1470. Shuffle the Array

Given the array `nums` consisting of `2n` elements in the form
`[x1,x2,...,xn,y1,y2,...,yn]`, return the array in the form
`[x1,y1,x2,y2,...,xn,yn]`.

```
nums = [2,5,1,3,4,7],       n = 3   ->  [2,3,5,4,1,7]
nums = [1,2,3,4,4,3,2,1],   n = 4   ->  [1,4,2,3,3,2,4,1]
nums = [1,1,2,2],           n = 2   ->  [1,2,1,2]
```

**Constraints:** `1 <= n <= 500`, `nums.length == 2n` and `1 <= nums[i] <= 10^3`.

The arms are `fn shuffle(nums: Vec[i32], n: i32) -> Vec[i32]`.

## Approaches

| file | mechanism |
|---|---|
| `shuffle.kara` ★ | one pass over the first half, each `x` pushed and then its partner `y`, `n` places on. O(n) |
| `shuffle_places.kara` | each place of the answer read from its own index, `(0..2 * n).map(\|k\| ..)`: an even place `2i` takes `nums[i]` and an odd one `nums[n + i]`. O(n) |
| `shuffle_fill.kara` | the answer made at its length by `Vec.filled(2 * n, 0)`, then each pair written to its two places. O(n) |
| `shuffle_packed.kara` | in place: every value is below 2^10, so each `y` is packed above its `x` in the first half by `nums[i] \|= nums[i + n] << 10`, and the pairs are unpacked from the back, where nothing still unread is overwritten. O(n), no second array |
| `shuffle_solution.kara` | a Rust solution as LeetCode's Rust users write it (`nums[..n].iter().zip(nums[n..].iter())` and `flat_map(\|(&x, &y)\| vec![x, y])`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 7 lines: LeetCode's three examples and three
more, `n = 1`, the values all 1000, and `n = 500` counting up (its first
four and last two values, `1 501 2 502 .. 500 1000`); and 3000 random
arrays of `n` from 1 to 500, values from 1 to top, top from 1 to 1000,
each answer folded in order into a checksum (`3000 random arrays: 1493296
values, checksum 651557357`). `shuffle.py` mirrors the ★ arm, and its
output is byte-identical. Every arm gives the same output under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the ★, places and fill arms check clean as first written. The packed arm, written with Rust's `mut nums: Vec[i32]` parameter, takes 2 fixes by `karac fix`'s count: the parameter to `nums: own Vec[i32]`, and `let mut nums = nums;` at the body's start. The Rust solution took one round of 14 fixes by `karac fix`'s count: `struct Solution;` to `struct Solution {}`, each `Vec<i32>` to `Vec[i32]`, the `&` dropped from the closure's `(&x, &y)` pattern, since a Kāra pattern matches through a reference, `vec![x, y]` to `[x, y].into_iter()`, the iterator `flat_map` takes, and `Solution::shuffle` to `Solution.shuffle`. Rust's `n as usize` stayed then; since kara's `usize_outside_ffi` lint (12-03) one more fix makes it `n as i64`, as `usize` is kept for FFI signatures, in the arm and in the differential's copy of it. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read literally: the `x`s and the `y`s as two queues, and the answer taken from their fronts in turn. LeetCode's examples, the edges (`n = 1` both ways round, the values all 1000, 1 and 1000 in turn, `n = 500` counting up), the constraints' most, and 1994 random arrays, half of `n` from 1 to 8 and half from 1 to 500, values from 1 to top, top from 1 to 1000. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the even places are the first half and the odd places the second, so reading them back undoes the shuffle |
| P3 | the answer is a rearrangement of `nums` |
| P4 | each value `v` turned to `1001 - v` first turns the answer's the same way |
| P5 | the first `k` pairs alone, `k` half of `n` rounded up, shuffle to the answer's first `2k` values |
| P6 | the ★ arm's answer |

All 60,090 checks pass on every arm: `2003 cases: checksum 751436628, 60090 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`. Python, laying out the answer by slice assignment, `out[0::2] = nums[:n]` and `out[1::2] = nums[n:]`, gives the same checksum.

The cases are written as Rust writes them, and check refused three of them until the compiler was fixed. The array of LeetCode's examples, `[([2, 5, 1, 3, 4, 7].to_vec(), 3), ..].to_vec()` into a `Vec[(Vec[i32], i32)]`, was refused as `(Vec[i64], i32)`: a list literal turned `.to_vec()` in a tuple took the default `i64` where its slot names `i32`. That was B-2026-11-26-78, fixed at a648c7a471. `cases.push((Vec.filled(1000, 1000), 500))` was refused the same way, the constructor's literal not taking the pushed tuple's slot: B-2026-11-26-86, fixed at kara 95bb5be7d1. A `collect()` in a pushed tuple, `cases.push(((1..=1000).collect(), 500))`, is still refused (B-2026-11-26-9), so those two cases are each bound first under a typed `let`, as check asks.

## Mutation testing

Ten edits to the differential, each run under both `karac __mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed, fails the same way under both backends and not by a crash.

| | edit | failures by property |
|---|---|---|
| M1 | ★: each x pushed twice, its y never | P1 2000, P2 2000, P3 1999, P6 8000 |
| M2 | ★: each pair pushed y first | P1 2000, P2 2000, P6 8000 |
| M3 | places: the even places read from the second half | P1 2000, P2 2000, P6 2000 |
| M4 | places: the ys read from the back | P1 2000, P2 2000, P3 1999, P5 1866, P6 2000 |
| M5 | fill: each odd place given its x again | P1 2000, P2 2000, P3 1999, P6 2000 |
| M6 | fill: the first pair never written | P1 2003, P2 2003, P3 2003, P4 2003, P6 2003 |
| M7 | packed: the x unpacked with its top bit lost | P1 829, P2 829, P3 829, P4 2003, P6 829 |
| M8 | packed: each y packed one bit lower, over the x | P1 2003, P2 2003, P3 2003, P4 2003, P6 2003 |
| M9 | solution: the first half zipped with itself | P1 2000, P2 2000, P3 1999, P6 2000 |
| M10 | solution: each pair laid out y first | P1 2000, P2 2000, P6 2000 |

## Benchmarks

The bench draws 1000 arrays of 1000 values once; then makes 200 passes, each punching one value of every array, chosen from the checksum so far, and shuffling it with the ★ arm, folding each answer into the checksum with each value weighted by its place. The C mirror writes into one `malloc`ed array per call, Rust and Kāra grow a `Vec` by `push`, and Go `append`s to a nil slice. Every implementation prints `200 passes over 1000 arrays of 1000 values: checksum 287691792`.

BENCHTAB

Measured by hand with `karac build --release`, best of three on a machine shared with a test run, Kāra takes 0.22 s against Rust's 0.19 s (0.22 s with overflow checks on), C's 0.12 s and Go's 1.20 s; Python takes 18.6 s.
