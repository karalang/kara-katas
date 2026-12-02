# 3143. Maximum Points Inside the Square

You are given a 2D array `points` and a string `s` where `points[i]`
represents the coordinates of point `i`, and `s[i]` represents the tag
of point `i`. A valid square is a square centered at the origin
`(0, 0)`, has edges parallel to the axes, and does not contain two
points with the same tag. Return the maximum number of points contained
in a valid square. A point is considered to be inside the square if it
lies on or within the square's boundaries, and the side length of the
square can be zero.

```
points = [[2,2],[-1,-2],[-4,4],[-3,1],[3,-3]], s = "abdca"  ->  2
points = [[1,1],[-2,-2],[-2,2]],               s = "abb"    ->  1
points = [[1,1],[-1,-1],[2,-2]],               s = "ccd"    ->  0
```

**Constraints:** `1 <= s.length, points.length <= 10^5`,
`points[i].length == 2`, `-10^9 <= points[i][0], points[i][1] <= 10^9`,
`s.length == points.length`, `points` consists of distinct
coordinates, `s` consists only of lowercase English letters.

## Approaches

A point lies in the square of half-side `d` when its radius
`max(|x|, |y|)` is at most `d`, so the square takes whole rings of equal
radius, and it is valid until it reaches some tag's second-nearest
point. The least second radius over all tags is therefore a hard limit,
and every point strictly inside it is in the best square.

| file | mechanism |
|---|---|
| `square.kara` ★ | one pass keeping each letter's nearest radius in a `Vec` of 26 and the least second radius seen so far, then the points strictly under that limit counted. O(n) |
| `square_sorted.kara` | the `(radius, tag)` pairs sorted, walked outward a whole ring of equal radius at a time with a `Set` of the tags inside, stopping at the first ring that repeats one. O(n log n) |
| `square_search.kara` | a square that is valid stays valid as it shrinks, so the largest valid half-side among the sorted distinct radii is found by binary search, each probe asking whether the points within it repeat a tag. O(n log n) |
| `square_map.kara` | a `Map` from each letter to the radii of its points (`entry(...).or_insert(...)`), each list sorted, and the least second radius among them the limit. O(n log n) |
| `square_solution.kara` | a Rust solution as LeetCode's Rust users write it: `s` rebound to its bytes, a `[i32::MAX; 26]` of nearest radii and one running least second radius; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 100000
points within 10^9 of the origin, the constraints' most and widest,
tagged from 26 letters; then 3000 random cases of 1 to 12 points within
5 of the origin, tagged from the first 1 to 6 letters, totalled and
folded into a checksum. `square.py` mirrors the ★ arm, and its output
is byte-identical.

```
2 1 0
100000 points: 3
3000 random cases: 4126 points in all, checksum 890465306
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every square centred on the origin with an integer
half-side from 0 to the farthest point is tried, the points on or inside
it gathered, and of the squares whose points repeat no tag the one
holding the most wins (none at all holds 0). It draws 2000 random cases
of 1 to 10 points within 5 of the origin, tagged from the first 1 to 6
letters, all before any arm answers. (The random points need not be
distinct, which the arms do not rely on.)

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the points and their tags in reverse order: the same answer |
| P3 | every point turned a quarter about the origin: the same answer |
| P4 | every tag renamed seven letters on: the same answer |
| P5 | every coordinate doubled: the same answer |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, 2861 points in all: checksum
397951592, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same cases, the squares of
half-side 0 to 5 each checked for a repeated tag with a `set`, gives the
same total and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a displaced nearest radius never made the limit | P1 384, P2 749, P6 384 |
| M2 | ★: the radius taken as |x| alone | P1 839, P3 765, P6 839 |
| M3 | sorted: the ring that repeats a tag taken up to the repeat | P1 658, P6 658 |
| M4 | sorted: the points taken one at a time, not by rings | P1 658, P6 658 |
| M5 | search: each probe one short of its radius | P1 1629, P6 1629 |
| M6 | search: the points on the square's edge left out | P1 1702, P6 1702 |
| M7 | map: the nearest radius made the limit | P1 1268, P6 1268 |
| M8 | map: the radii left unsorted | P1 903, P2 1005, P6 903 |
| M9 | solution: a second radius never lowers the limit | P1 717, P2 648, P6 717 |
| M10 | solution: the nearest radii on the limit counted | P1 1242, P6 1242 |

## Benchmarks

The bench runs the ★ arm on eight cases of 100000 points, the
constraints' most, within 10^9 of the origin, tagged from 26 letters;
all drawn before any is answered, each answered 8 rounds over, in all
five languages. Every implementation prints `8 cases of 100000 points,
8 rounds: checksum 490865644`.

BENCHTAB

## Verification

All five arms print the same output as `square.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

`square_search.kara` was written with a `repeats` helper taking
`tags: ref Vec[u8]`, on the guess that `s.bytes()` gives a `Vec`; it
gives a `Slice[u8]`, and `karac check` refused the call with E0200,
naming both remedies: `.to_vec()` at the call, or a `Slice[u8]`
parameter. `karac fix` applied the first, so each probe copies the
tags; the cost is the same O(n) as the probe's own scan. The
differential's renaming of tags, written `c as u8`, was refused with
E_CHAR_AS_NARROW_INT (a `char` does not fit in 8 bits), and `karac fix`
made it `c as u32 as u8`. The other arms checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 18 fixes; a second run found nothing left. `struct
Solution {}` was added; `Vec<Vec<i32>>` became `Vec[Vec[i32]]`;
`s.as_bytes()` became `s.bytes()`; both `i32::MAX` became `i32.MAX`;
`|&&d|` became `|d|`; and in the glue the `Vec<Vec<...>>` types became
`Vec[Vec[...]]`, `|&x|` became `|x|`, `Solution::` became `Solution.`,
the `s.clone()` became `s`, and the `as i64` on the result was dropped
(an `i32` widens on its own). The `as usize` and `as i32` casts were
kept as written.
