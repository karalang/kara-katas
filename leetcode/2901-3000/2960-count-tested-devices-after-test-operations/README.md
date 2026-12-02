# 2960. Count Tested Devices After Test Operations

You are given a **0-indexed** integer array `batteryPercentages` having
length `n`, denoting the battery percentages of `n` **0-indexed**
devices.

Your task is to test each device `i` **in order** from `0` to `n - 1`,
by performing the following test operations:

- If `batteryPercentages[i]` is **greater** than `0`:
  - **Increment** the count of tested devices.
  - **Decrease** the battery percentage of all devices with indices
    `j` in the range `[i + 1, n - 1]` by `1`, ensuring their battery
    percentage **never goes below** `0`, i.e,
    `batteryPercentages[j] = max(0, batteryPercentages[j] - 1)`.
  - Move to the next device.
- Otherwise, move to the next device without performing any test.

Return *an integer denoting the number of devices that will be tested
after performing the test operations in order.*

```
batteryPercentages = [1, 1, 2, 1, 3]  ->  3
batteryPercentages = [0, 1, 2]        ->  2
```

**Constraints:** `1 <= n == batteryPercentages.length <= 100`; `0 <=
batteryPercentages[i] <= 100`.

## Approaches

| file | mechanism |
|---|---|
| `tested.kara` ★ | a running count: every device tested so far has taken one percent from each later device, so device i is tested when its battery is still above the number tested before it. O(n) |
| `tested_simulate.kara` | the operations simulated on a copy: each device above 0 tested, and every later battery lowered by one and held at 0 with `max(0)`. O(n^2) |
| `tested_fold.kara` | the batteries folded into the count, each adding one when above the count so far. O(n) |
| `tested_scan.kara` | `scan` with the count as its state, each battery mapped to whether it is tested, and the tested ones counted. O(n) |
| `tested_solution.kara` | a Rust solution as LeetCode's Rust users write it: the batteries taken by value and walked with `into_iter()`, a mutable `ans` compared against each, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 100
devices, LeetCode's most, all at 100 percent and rising from 0 to 99;
then a total and a checksum over 20000 random cases of 1 to 100 devices
at up to 3, 20 or 100 percent. `tested.py` mirrors the ★ arm and its
output is byte-identical.

```
3 2
100 99
20000 random cases: 369944 tested, checksum 32968021
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the devices visited in order with `while` loops, one
above 0 tested and every device after it lowered by one unless at 0.
It draws 2000 random cases of 1 to 12 devices at up to 2, 6 or 100
percent, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | a device at 0 appended: the same count |
| P3 | every battery doubled: no fewer tested |
| P4 | every battery capped at the number of devices: the same count |
| P5 | never more than the devices, nor than the fullest battery |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, 7591 tested: checksum 738312048,
60000 checks over 5 arms: 0 failures` under every lane in Verification,
and a Python reading over the same cases gives the same total and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a battery equal to the count tested | P1 998, P5 585, P6 998 |
| M2 | ★: the count starts at one | P1 1007, P4 571, P5 612, P6 1007 |
| M3 | simulate: the device right after a test not lowered | P1 434, P5 192, P6 434 |
| M4 | simulate: a device at 1 percent not tested | P1 993, P4 571, P6 993 |
| M5 | fold: an untested device resets the count | P1 1143, P2 1405, P3 83, P6 1143 |
| M6 | fold: the count starts at one | P1 1007, P4 571, P5 612, P6 1007 |
| M7 | scan: a battery equal to the count tested | P1 998, P5 585, P6 998 |
| M8 | scan: the state never grows | P1 1119, P5 802, P6 1119 |
| M9 | solution: a battery one above the count not tested | P1 993, P4 571, P6 993 |
| M10 | solution: each test counted twice | P1 1368, P4 650, P5 973, P6 1368 |

## Benchmarks

The bench draws 100000 rows of 100 devices at 0 to 100 percent,
LeetCode's most, all first, then answers each 3 times by the ★ arm in
all five languages, each answer folded into the checksum. Every
implementation prints `100000 rows of 100 devices, 3 rounds: checksum
607311406`.

BENCHTAB

## Verification

All five arms print the same output as `tested.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own and the differential checked clean as written,
the scan arm's closure taking its state by value and returning
`Some((next state, item))`, as Kāra's `scan` has it.

LeetCode's Rust template took 12 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; the
`Vec<i32>` parameter, consumed by `into_iter()`, became `own Vec[i32]`;
the `&Vec<i64>` parameter became `ref Vec[i64]`; `Solution::` took
`.`, `|&x|` lost its `&`, and the wrapper's widening `as i64` went.
