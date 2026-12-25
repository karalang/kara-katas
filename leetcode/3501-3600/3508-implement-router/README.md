# 3508. Implement Router

Design a router that stores packets
`(source, destination, timestamp)` up to a
memory limit. Implement `Router`:

- `Router(memoryLimit)` initializes an empty
  router that can store at most `memoryLimit`
  packets.
- `addPacket(source, destination, timestamp)`
  stores the packet and returns `true`, unless
  an identical packet is already stored, in
  which case it returns `false` and stores
  nothing. If the router is full, the oldest
  stored packet is removed first to make room.
- `forwardPacket()` removes and returns the
  oldest stored packet as
  `[source, destination, timestamp]`, or `[]`
  when no packet is stored.
- `getCount(destination, startTime, endTime)`
  returns how many stored packets have that
  destination and a timestamp in the inclusive
  range `[startTime, endTime]`.

`addPacket` calls arrive with non-decreasing
timestamps.

```
Router(3)
addPacket(1, 4, 90)   ->  true
addPacket(2, 5, 90)   ->  true
addPacket(1, 4, 90)   ->  false
addPacket(3, 5, 95)   ->  true
addPacket(4, 5, 105)  ->  true   (evicts [1,4,90])
forwardPacket()       ->  [2, 5, 90]
addPacket(5, 2, 110)  ->  true
getCount(5, 100, 110) ->  1

Router(2)
addPacket(7, 4, 90)   ->  true
forwardPacket()       ->  [7, 4, 90]
forwardPacket()       ->  []
```

**Constraints:** `2 <= memoryLimit <= 10^5`;
`1 <= source, destination <= 2 * 10^5`;
`1 <= timestamp <= 10^9`; at most `10^5` calls
in total. Each arm is a struct with
`new(memory_limit)`,
`add_packet(mut ref self, source: i64,
destination: i64, timestamp: i64) -> bool`,
`forward_packet(mut ref self) -> Vec[i64]` and
`get_count(self, destination: i64,
start_time: i64, end_time: i64) -> i64` -- the
star arm as `Router`, the solution arm as
`SolutionRouter` and the brute as
`RouterBrute`, so the differential can hold all
three at once. The arms are total outside the
stated guarantees in the ways the harnesses
exercise: forwarding or counting on an empty
router answers `[]` / `0`, an unknown
destination counts `0`, and a non-positive
limit (out of constraint) rejects every add.

## Approaches

The load-bearing guarantee is that add
timestamps never decrease. Departures are
always oldest-first -- eviction and forwarding
both take the front of the arrival order -- so
for any one destination, its packets also leave
in the order they arrived, and its stored
timestamps are a suffix of a sorted list. That
is what lets the star arm answer `get_count`
with binary searches instead of a scan, while
the other two arms show what the same contract
costs without that index: a ring that counts by
walking its slots, and a plain vector that
scans and shifts for everything.

| file | mechanism |
|---|---|
| `router.kara` ★ | FIFO `VecDeque[(i64, i64, i64)]` of stored packets, a `Set` of the same triples for the duplicate check, and `Map[i64, DestTimes]` giving each destination a `Vec` of its timestamps with a head index counting departures from its front. Dropping the oldest is `pop_front`, a set removal and one head increment (the vector is compacted from its head once that passes 1024 and half the vector); `get_count` is two `partition_point` binary searches, the lower bound raised to the head so departed timestamps never count. add/forward O(1) expected/amortized, get_count O(log n), space O(limit) |
| `router_solution.kara` | a fixed ring buffer of exactly `memory_limit` slots allocated once in `new`, with a head index and a live size, plus a `Map[(i64, i64, i64), i64]` of triple counts for the duplicate check. The oldest packet is at the head: forwarding reads it and advances the head, adding to a full router overwrites the head slot and advances past it, so eviction and insertion are the same write. No per-destination index -- `get_count` walks the live ring slots counting matches. add/forward O(1) expected, get_count O(limit), space O(limit), no allocation after `new` |
| `router_brute.kara` | the statement literally with one plain `Vec[(i64, i64, i64)]` in arrival order: adding scans for the exact triple, a full router `remove(0)`s (shifting every survivor) before pushing, forwarding `remove(0)`s and returns it, and `get_count` scans the whole vector. No set, no map, no index. add/forward/get_count O(limit), space O(limit) |
| `differential.kara` | the three arms against a literal oracle (one `Vec` in arrival order; duplicate by `contains`, dropping the oldest rebuilds the vector from its tail slice, count by `filter(...).count()`), fourteen properties |

Idiomatic probing notes. Everything the star
arm is built from worked as written:
`VecDeque.with_capacity(limit)` with
`push_back` / `pop_front().unwrap()` /
`front()` / `is_empty()`, a
`Set[(i64, i64, i64)]` whose `insert` returns
whether the triple was new, `contains` and
`remove` on triples, `Map[i64, DestTimes]` with
`entry(destination).or_insert(...).times.push(...)`
appending through the entry,
`get_mut(destination).unwrap().head += 1`
advancing a head in place, `contains_key`, and
`times.partition_point(|t| *t < start_time)` /
`|t| *t <= end_time` for the two bounds
(including on a slice, `v[head..v.len()]`, and
`.to_vec()` on that slice for compaction).
Three natural spellings are rejected, each with
a diagnostic naming the Kāra form, and the arms
use exactly those forms -- no silent workaround
is hidden anywhere: `queue.push(packet)` is
``error[E0236]: no method 'push' on type
'VecDeque': a `VecDeque` names it `push_back` ``,
`present.add(packet)` is ``error[E0236]: no
method 'add' on type 'Set': `add` is
JavaScript's and Java's; Kāra's is `insert` ``,
and `times.lower_bound(start_time)` is
``error[E0236]: no method 'lower_bound' on type
'Vec'`` (the bound is `partition_point`). Ledger
row B-2026-12-24-7 cites these three spellings.
One gap shapes the design rather than just a
name: a `VecDeque` is indexable (`queue[0]`
works) but has no `partition_point` --
``error[E0236]: no method 'partition_point' on
type 'VecDeque'`` -- so per-destination
timestamps cannot live in a deque if `get_count`
is to binary-search them; the `Vec` plus head
index is the idiomatic substitute, with
compaction keeping it bounded. Everything else
probed worked as written: `Vec.remove(0)` and
`packets.contains(packet)` for the brute arm,
`Vec.filled(limit, (0, 0, 0))` and tuple-slot
assignment for the ring, `*counts.entry(packet)
.or_insert(0) += 1` for the solution arm's
counts, `iter().filter(|p| ...).count()` for
the oracle, and booleans printing as
`true` / `false` in an f-string. No other
feature gap found; nothing here needs a ledger
row beyond the `VecDeque` `partition_point`
absence noted above.

The harness encodes a call sequence as ops
`(kind, a, b, c)`: kind 0 is
`add_packet(a, b, c)`, kind 1 is
`forward_packet()` and kind 2 is
`get_count(a, b, c)`. Every result folds into a
checksum by `(check * 131 + got % 1000000007)
% 1000000007`, tagged by kind so result shapes
cannot alias: an add folds 11 for `true` and 10
for `false`; a forward folds 20 when empty,
otherwise 21 then source, destination and
timestamp; a get_count folds 30 then the count.

All three arms print the same 3 lines: the two
public examples above plus the edges -- forward
and get_count on empty, a duplicate rejected
without evicting, eviction of the oldest at the
limit, the evicted triple re-added at the same
timestamp (evicting the next oldest), counts at
and outside the stored timestamp, an unknown
destination, FIFO forwards down to empty, and
the constraint bounds `200000` / `1000000000`
-- space-joined (`true true false true true
[2,5,90] true 1 true [7,4,90] [] [] 0 true
false true true true 2 0 0 [3,5,10] [1,5,10]
[] 0 true 1 [200000,200000,1000000000]`); a big
case, 10000 formula-generated calls on a router
of limit 100 (kind by `i % 10`: six adds, two
forwards, two get_counts; sources striding
through a pool of 12, destinations through a
pool of 6, the timestamp advancing every ten
calls, get_count windows covering the last 500
ticks), which answers `big: 10000 ops, checksum
457996589`; and 200 random sequences from the
LCG (seed 3508: limit in `2..9` drawn first,
then 60 calls at four draws each, kind add
6/10, forward 2/10, get_count 2/10, sources
from a pool of 6, destinations from a pool of
4, the timestamp clock starting at 1 and
advancing by `0..2` on every call so adds are
non-decreasing and duplicates, evictions and
forwards are all common, get_count windows
ending at the clock and starting `0..19` ticks
earlier), which answer `200 random sequences:
checksum 506366181`. `router.py` mirrors the ★
arm (deque, set, per-destination timestamp list
with head index and `bisect`) and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and a literal oracle: stored packets in
arrival order in one `Vec`, a duplicate found
by `contains`, dropping the oldest (eviction or
forward) rebuilding the vector from its tail
slice rather than removing in place, and a
count as a `filter(...).count()` over the whole
vector -- no queue, set, map, ring or in-place
removal shared with any arm. 1000 random
sequences from the harness recipe (limit `2..9`,
60 calls), every result compared across all
three arms and the oracle, plus a fixed
property suite on a fresh router of one arm per
sequence, rotating through the arms.

| | property |
|---|---|
| P1 | every arm's result equals the oracle's |
| P2 | the arms agree with each other |
| P3 | a get_count result is within `0..limit` |
| P4 | `get_count` does not mutate: a repeated call answers the same |
| P5 | widening the window never lowers the count, and the oracle agrees on the widened window |
| P6 | after an add, accepted or rejected as a duplicate, that destination and timestamp are stored at least once |
| P7 | forward and get_count on an empty router answer `[]` and `0` |
| P8 | a duplicate triple is rejected |
| P9 | adding at the limit evicts the oldest, and the evicted triple can be re-added at the same timestamp, evicting the next oldest |
| P10 | counts are inclusive at both ends, `0` outside the stored timestamps and for an unknown destination |
| P11 | forwards come out in FIFO order |
| P12 | forwarding removes the packet from its destination's count |
| P13 | after draining to empty, adding and forwarding work again and the count returns to `0` |
| P14 | per-destination counts over the whole destination pool sum to the stored packet count, which never exceeds the limit |

All 355,491 checks pass: `1000 sequences:
checksum 743962277, 355491 checks over 3 arms:
0 failures`. The checksum folds in each oracle
result with the harness tagging.

## Benchmarks

The bench drives one router of limit 10000
through 1000000 calls generated from the LCG
(seed 3508, four draws per call: add 6/10
naming a source in `1..1000` and a destination
in `1..64`, forward 2/10, get_count 2/10 naming
a destination in `1..64` and the window ending
at the clock, starting `0..4999` ticks earlier;
the timestamp clock starts at 1 and advances by
`0..2` on every call, so add timestamps are
non-decreasing and the router stays at its
limit, evicting constantly), folding every
result into the checksum with the harness
tagging. Every implementation prints `1000000
ops: checksum 357899516`; that sink was verified
identical across the Kara, Rust (including
overflow-checks), C and Python mirrors, and `bench.sh` checks the compiled
Kara sink against the mirrors before timing.
Generation is inside the timed region for every
implementation. The C mirror hand-rolls the
same three structures -- a ring of limit slots
for the FIFO, an open-addressing hash table
keyed by the triple packed into 64 bits (exact
under the bench bounds, rebuilt from the ring
when tombstones pile up), and a growable
timestamp array with head index per destination
`1..64`, the destination map a direct array
because the bench pool is 64 wide. The Go
mirror is written but untested -- no Go
toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (load about 2.7--3.0, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 292 ms, Rust 188 ms (188 ms overflow-checks), C 79 ms, Python 3.45 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
