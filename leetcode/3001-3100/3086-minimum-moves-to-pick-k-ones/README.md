# 3086. Minimum Moves to Pick K Ones

You are given a binary array `nums` of length `n`, a **positive**
integer `k` and a **non-negative** integer `maxChanges`.

Alice plays a game, where the goal is for Alice to pick up `k` ones from
`nums` using the **minimum** number of **moves**. When the game starts,
Alice picks up any index `aliceIndex` in the range `[0, n - 1]` and
stands there. If `nums[aliceIndex] == 1`, Alice picks up the one and
`nums[aliceIndex]` becomes `0` (this does not count as a move). After
this, Alice can make **any number** of **moves** (**including zero**)
where in each move Alice must perform **exactly** one of the following
actions:

- Select any index `j != aliceIndex` such that `nums[j] == 0` and set
  `nums[j] = 1`. This action can be performed **at most** `maxChanges`
  times.
- Select any two adjacent indices `x` and `y` (`|x - y| == 1`) such
  that `nums[x] == 1`, `nums[y] == 0`, then swap their values (set
  `nums[y] = 1` and `nums[x] = 0`). If `y == aliceIndex`, Alice picks
  up the one after this move and `nums[y]` becomes `0`.

Return *the **minimum** number of moves required by Alice to pick
**exactly** `k` ones*.

```
nums = [1,1,0,0,0,1,1,0,0,1], k = 3, maxChanges = 1  ->  3
nums = [0,0,0,0],             k = 2, maxChanges = 3  ->  4
```

**Constraints:** `2 <= n <= 10^5`; `0 <= nums[i] <= 1`; `1 <= k <=
10^5`; `0 <= maxChanges <= 10^5`; `maxChanges + sum(nums) >= k`.

## Approaches

A one at distance d from Alice takes d swaps to reach her, and a made
one takes 2 moves: made beside her, then swapped in. So the ones under
her and beside her (a run of up to 3 ones, from its middle) cost 0, 1
and 1, every one farther away costs at least 2, and a made one costs
exactly 2. If the run and the changes reach k, that is the answer.
Otherwise every change is used, and the other k - maxChanges ones are
walked in: they are best taken as consecutive ones, with Alice on their
median.

| file | mechanism |
|---|---|
| `moves.kara` ★ | the ones' places and the longest run in one pass; each window of k - maxChanges ones costed to its median by prefix sums. O(n) |
| `moves_running.kara` | the first window's cost summed once, then each slide drops the first one, adds the next, and moves the median on, which takes the step between the medians off an odd window and changes nothing for an even one. O(n) |
| `moves_windows.kara` | the ones' places cut by `windows(need)`, each window's distances to its middle summed by `iter().map(..).sum()`, the least by `min`. O(n need) |
| `moves_center.kara` | Alice on each one in turn, the need nearest ones gathered by two pointers walking out from her, the nearer side first; the run counted as a one and the ones beside it. O(n need) |
| `moves_solution.kara` | a Rust solution as LeetCode's Rust users write it: the places in a `Vec<i64>`, the best of 3 around each one, prefix sums and each window's cost by `x * (mid - l) as i64 - (pre[mid] - pre[l])`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 100000
places with a one on every other, picking 40 ones with 10 changes and
1000 with 100000; then 20000 random arrays of 2 to 40 places, ones with
chance 1/4, 1/2 or 3/4, each with 0 to 5 changes and k from 1 to the
ones plus changes, the moves summed and a checksum. `moves.py` mirrors
the ★ arm, and its output is byte-identical.

```
3 4
470 1998
20000 random arrays: moves sum 471831, checksum 444240398
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the game itself, searched breadth first from every
place Alice may stand, a state being the array as a bit mask, the ones
picked and the changes used, and each move one of the two the
statement allows. It draws 2000 random arrays of 2 to 7 places, ones
with chance 1/4, 1/2 or 3/4, each with 0 to 3 changes and k from 1 to
the ones plus changes (at most 5), all before any arm answers.

| | property |
|---|---|
| P1 | the moves are the literal reading's |
| P2 | the array reversed: the same moves |
| P3 | a zero added at each end: the same moves |
| P4 | one more change allowed: no more moves |
| P5 | at least k - 1 moves, and one more one to pick (when there is one) takes no fewer |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, moves sum 4440: checksum
230274972, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a separate Python search of the same game over the
same arrays gives the same sum and checksum. On a failure it prints the
first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a run of 3 taken as 2 | P1 152, P4 101, P6 152 |
| M2 | ★: the window measured from its first one, not its median | P1 92, P2 51, P6 92 |
| M3 | running: the median step taken off an even window | P1 29, P2 15, P4 18, P5 9, P6 29 |
| M4 | running: the new one measured from the next median | P1 37, P2 15, P4 29, P5 15, P6 37 |
| M5 | windows: each window measured from its first one | P1 92, P2 51, P6 92 |
| M6 | windows: the run never reset by a zero | P1 280, P6 280 |
| M7 | center: the farther side taken | P1 10, P2 5, P6 10 |
| M8 | center: one one too few gathered | P1 165, P4 132, P5 57, P6 165 |
| M9 | solution: a made one costing 3 | P1 833, P4 104, P5 16, P6 833 |
| M10 | solution: the changes costing 1 each in the window case | P1 87, P4 58, P5 16, P6 87 |

## Benchmarks

The bench builds 8 arrays of 400000 places, each a one with chance
1/2, all first, then answers each three times by the ★ arm in all five
languages, with k from 1000 to over 3000 and few enough changes that
every answer walks a window, every answer folded into the checksum.
Every implementation prints `8 arrays of 400000 places, 3 rounds:
checksum 456254026`.

BENCHTAB

## Verification

All five arms print the same output as `moves.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of our own checked clean as written. The differential's
search first cleared a bit with Rust's `m & !(1 << x)`; `karac check`
refused `!` on an integer with E0001 ("use `not` for a bool, `~` for an
integer's bitwise complement"), and `karac fix` wrote `~` at all three
places.

LeetCode's Rust template took 23 `karac fix` edits in one run, the glue
included: `struct Solution {}` was added; `Vec<i32>` and `Vec<i64>`
became `Vec[..]` and `Vec::new()` became `Vec.new()`; the casts `i as
i64`, `(k - mc) as usize`, `(mid - l) as i64` and `(r - mid) as i64`
were dropped as redundant, and so was the `0i64`
suffix; `&&` became `and`; `vec![0i64; m + 1]` became `Vec.filled(m +
1, 0)` and `i64::MAX` became `i64.MAX`; in the glue `&Vec<i64>` became
`ref Vec[i64]`, the closure's `|&x|` became `|x|`, and `Solution::`
became `Solution.`.
