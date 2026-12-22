# 1826. Faulty Sensor

Two sensors record the same sequence of values, but one of them is
faulty: it dropped exactly one value, so everything after the drop
is shifted by one position (and its last recorded value is whatever
came next). Both arrays have the same length `n`. Return `1` or `2`
for the faulty sensor, or `-1` when it cannot be determined.

```
sensor1 = [2,3,4,5],       sensor2 = [2,1,3,4]       ->  1
sensor1 = [2,2,2,2,2],     sensor2 = [2,2,2,2,5]     -> -1
sensor1 = [2,3,2,2,3,2],   sensor2 = [2,3,2,3,2,7]   ->  2
```

**Constraints:** `sensor1.length == sensor2.length`,
`1 <= sensor1.length <= 100`, `1 <= sensor1[i], sensor2[i] <= 100`.
The harness and bench draw past the length constraint (100000
numbers) to probe at scale; harness values run 0 to 3 so repeats
make many cases genuinely undetermined, bench values 0 to 100.

Each arm is `fn bad_sensor(sensor1: Vec[i32], sensor2: Vec[i32]) ->
i32` (the solution arm as `Solution.bad_sensor`, taking `own
Vec[i32]`s). Past the first difference at `i`, sensor 1 being faulty
means `sensor1[i..n-1]` equals `sensor2[i+1..n]`, and vice versa;
both or neither holding (or no difference at all) is `-1`.

## Approaches

| file | mechanism |
|---|---|
| `bad_sensor.kara` ★ | walk to the first difference, then test both hypotheses with loops over the shifted tails. O(n) |
| `bad_sensor_solution.kara` | the Solution template's arm: `zip`/`enumerate` to the first difference, then compare the shifted tails as slices. O(n) |
| `bad_sensor_brute.kara` | simulate every drop position for each sensor; a sensor can be faulty when some drop makes its array consistent with the other's. O(n^2) |
| `differential.kara` | the three arms against the statement read literally, five more properties |

Cases are generated from a ground truth of `n + 1` values: one
sensor drops one value (its array is the truth without the dropped
value, truncated to `n`), the other records the first `n`.

The ★ and solution arms print the same 3 lines: LeetCode's three
examples, identical arrays, a single differing value, and a
difference only in the last slot (`1 -1 2 -1 -1 -1`); 100000-length
sensors drawn from 0 to 3 (`100000-length sensors: 2`); and 2000
random cases of 1 to 40 numbers from 0 to 3 (`2000 random cases:
1899 in all, checksum 874721069`). The brute arm prints the same
first and third lines, but its big line runs the same draws on
their first 2000 numbers only (`first 2000 of 100000-length
sensors: -1`). `bad_sensor.py` mirrors the ★ arm, and its output
is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the statement
read literally: a sensor can be the faulty one when some drop
position in the truth (the other array plus one unknown last
value) leaves every constrained slot matching. 1500 random cases
of 1 to 12 numbers from 0 to 3, each case fully drawn before any
arm answers.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | the answer is -1, 1 or 2 |
| P3 | swapping the sensors swaps 1 and 2, keeps -1 |
| P4 | shifting every value by the same amount changes nothing |
| P5 | the verdict matches which sensors could be faulty |
| P6 | the arms agree |

All 12,000 checks pass on every arm: `1500 cases: checksum
624608566, 12000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 rounds of 100000 numbers drawn from
0 to 100, the dropped value at position 99990 so the first-difference
scan runs almost the whole array, the faulty sensor alternating
each round. Every implementation prints `200 rounds of 100000
numbers: checksum 816296704`.

BENCHTAB

Benchmark numbers are pending a hyperfine run of `bench/bench.sh`; no
measurements are recorded yet.
