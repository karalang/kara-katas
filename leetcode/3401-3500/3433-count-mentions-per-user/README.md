# 3433. Count Mentions Per User

There are `numberOfUsers` users, numbered
`0` to `numberOfUsers - 1`, all initially online.
An event is either `["MESSAGE", timestamp,
mentions]`, where `mentions` is a space-separated
string of tokens -- `id<number>` for one user,
`ALL` for every user, or `HERE` for every user
online at that time -- or `["OFFLINE", timestamp,
id]`, which takes that user offline for 60 time
units, after which they automatically come back
online. Duplicate tokens count each time they
appear, and an `id` or `ALL` mention counts even
for an offline user. Status changes are processed
before messages at the same timestamp, and the
events may not be sorted by timestamp. Return how
many times each user was mentioned.

```
numberOfUsers = 2
events = [["MESSAGE","10","id1 id0"],
          ["OFFLINE","11","0"],
          ["MESSAGE","71","HERE"]]     ->  [2,2]
events = [["MESSAGE","10","id1 id0"],
          ["OFFLINE","11","0"],
          ["MESSAGE","12","ALL"]]      ->  [2,2]
events = [["OFFLINE","10","0"],
          ["MESSAGE","12","HERE"]]     ->  [0,1]
```

In the first example both users are mentioned by
id at time 10; user 0 is offline from 11 and back
at exactly 71, so the `HERE` at 71 reaches both.
In the second the `ALL` at 12 reaches user 0 even
though they are offline then. In the third user 0
went offline at 10 and the `HERE` at 12 reaches
only user 1. The boundary rules are the whole
problem: offline at `t` means offline for message
times in `[t, t + 60)` and online again at
`t + 60`, and an `OFFLINE` event at the same
timestamp as a message is applied first, so the
sort key is (timestamp, `OFFLINE` before
`MESSAGE`), not timestamp alone.

**Constraints:** `1 <= numberOfUsers <= 100`;
`1 <= events.length <= 100`; each event has
exactly 3 strings; `1 <= timestamp <= 10^5`; an
`OFFLINE` event's user is guaranteed online at
that time. Each arm is
`fn count_mentions_per_user(number_of_users: i64,
events: Vec[Vec[String]]) -> Vec[i64]` (the
solution arm as `Solution.count_mentions_per_user`;
the brute arm as `count_mentions_per_user_brute`).
An empty event list (outside the constraints)
answers all zeros on all three arms; timestamps
of 0 in the harness cases behave as the interval
rule says.

The three arms are three ways of knowing who is
online: keep each user's return time and compare
it with the message time (with `ALL` deferred to
a lazy counter), keep explicit online flags
flipped by a FIFO expiry queue, or recompute the
online set from every offline event for every
message.

## Approaches

| file | mechanism |
|---|---|
| `count_mentions_per_user.kara` ★ | sort by (timestamp, `OFFLINE` before `MESSAGE`) with `sort_by` and `Ordering`; `back[i]` holds user `i`'s return time (offline + 60, initially 0), so online at `t` is `back[i] <= t`; an `ALL` token only bumps a lazy counter added to every answer at the end, a `HERE` token scans the return times, an `idN` token parses `tok.substring(2)` and counts that user. O(E log E + H * U) time for E events, H `HERE` tokens and U users, O(E + U) extra space |
| `count_mentions_per_user_solution.kara` | the Solution template's arm: the same sort, explicit `online` flags, and a FIFO expiry queue of (return time, user) pairs in parallel vectors. Sorted offline times are nondecreasing, so return times enqueue in nondecreasing order and the queue front is popped while its return time has been reached, before each event; `ALL` and `HERE` both scan the flags, `idN` counts directly. O(E log E + M * U) time for M `ALL`/`HERE` tokens, O(E + U) extra space |
| `count_mentions_per_user_brute.kara` | the definition literally: the same sort, but no status state carried between messages -- for each `MESSAGE` at time `t` every user starts online and every `OFFLINE` event in the whole list is scanned, marking its user offline when `offline_time <= t < offline_time + 60`, before the tokens are counted against that recomputed set. O(E log E + M * (E + U)) time for M messages, O(E + U) extra space |
| `differential.kara` | the three arms against a latest-offline oracle (online at `t` decided per user from the latest offline start at or before `t`), fifteen more properties, and fixed example / empty / return-boundary / same-timestamp / duplicate-token cases |

Idiomatic probing notes. `e[2].split(" ")` iterates
the mention tokens directly in a `for` loop
(probed), and `i64.parse(...).unwrap()` parses the
timestamp, the offline id and -- after
`tok.substring(2)` strips the `id` prefix, probed
on `"id12"` giving `"12"` -- the mentioned user,
so no hand-rolled digit scan is needed anywhere.
The sort comparator must return an `Ordering`:
a first draft returning the integers `0` / `-1` /
`1` for the tie cases was rejected with
`error[E0200]` ("expected 'Ordering', found
'i64'", probed), so the arms spell the tie-break
as `Ordering.Equal` / `Ordering.Less` /
`Ordering.Greater` next to `ta.cmp(tb)`; an
integer-returning comparator is not accepted.
`Vec.filled(users, true)` gives the solution and
brute arms their `Vec[bool]` online flags,
`Vec.filled(users, 0)` the counters and return
times, `Vec[i64]` equality compares whole answers
in the differential, and the harness generator
reborrows its `mut ref` seed into `next_random`
-- all check as written (probed). The generator's
mentions value unifies a string literal branch
(`"ALL"` / `"HERE"`) with a `parts.join(" ")`
branch without annotation. `karac fmt --check`
would collapse the harness's shown-case list onto
one line and expand the differential's `Tally`
struct (the bench Kara file is already
fmt-clean), exactly as it would for the
neighbouring katas; they stay in the pattern's
shape.

All three arms print the same 3 lines: the
examples above plus one user with no events,
`ALL` and `HERE` over three online users, `HERE`
at exactly the return instant (70 after offline
at 10) and one unit before it (69), a
same-timestamp status change listed after its
message, duplicate `id` tokens, a mixed
`ALL HERE id1` while user 1 is offline, the first
example shuffled out of order, a two-digit
`id11` among twelve users, going offline again
after returning, `ALL` while offline followed by
`HERE` at the return instant, and two users
offline at the same timestamp
(`2,2 2,2 0,1 0 1,1,1 1,1,1 1,1 0,1 0,1 3,1 2,2
2,2 0,0,0,0,0,0,0,0,0,0,0,2 2,3 2,2 1,2,1`); a
big case of 100 users over 50 rounds of 100 time
units -- the 50 even users offline at each round
start, `HERE` and `ALL` at +10, `HERE` at +60
when the evens are back exactly, `id99 id99` at
+61, so an even user gains 2 per round, an odd
user 3 and user 99 gains 5 (`big case: 12600 100
150 250`, the sum and users 0, 1 and 99); and
2000 random cases from the LCG (1..8 users, 0..20
events generated in nondecreasing time with eight
draws per event always -- time step, kind,
candidate, mention type, token count and three
token users -- emitting `OFFLINE` only when the
candidate is online at that time, tracked by
return time in the generator, and falling back to
a `MESSAGE` otherwise, so the offline guarantee
holds by construction; same-timestamp
message-before-offline orders occur in the
generated list and the arms' sort fixes them)
(`2000 random cases: checksum 203683692`). The
checksum folds every count in as
`check = (check * 131 + x + 1) % 1000000007`.
`count_mentions_per_user.py` mirrors the ★ arm
(sort key `(timestamp, OFFLINE first)`, return
times, lazy `ALL`) and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and a latest-offline oracle: for a `HERE`
token at time `t`, user `i` is online exactly
when there is no `OFFLINE` event for `i` at or
before `t`, or the latest such start satisfies
`start + 60 <= t`, found by scanning every event
per user per token. No arm phrases it that way:
the star sweeps a return-time array in sorted
order, the solution flips explicit flags from an
expiry queue, and the brute marks every covering
offline interval afresh per message. 1500 random
cases from the LCG (1..6 users, 0..16 events,
time steps multiples of 15 up to 60 so messages
land exactly on return instants and on offline
timestamps often, the same eight-draw
offline-valid generation as the harness), plus
fixed example, empty, return-boundary,
same-timestamp and duplicate-token cases on all
three arms and the oracle before the loop.

| | property |
|---|---|
| P1 | the three arms equal the latest-offline oracle |
| P2 | bounds: every count between 0 and the total token count, sum at most users * tokens |
| P3 | reversing the event list changes nothing (sort restores order, status changes first) |
| P4 | rotating the event list changes nothing |
| P5 | deleting every `OFFLINE` event never lowers any count |
| P6 | rewriting `HERE` as `ALL` gives exactly the no-offline answer |
| P7 | appending an `ALL` message at time 100000 adds exactly one to every user |
| P8 | appending a `HERE` at time 100000 does the same (everyone is back) |
| P9 | appending `id0 id0` adds two to user 0 and nothing to anyone else |
| P10 | shifting every timestamp by 500 changes nothing |
| P11 | deleting every `MESSAGE` leaves all zeros |
| P12 | the whole timeline repeated 100000 later exactly doubles every count |
| P13 | sum identity: `ALL` tokens * users + one per `id` token + the online headcount at each `HERE` token |
| P14 | appended boundary: user 0 offline at 100000 is missed by `HERE` at 100059, reached at exactly 100060 |
| P15 | appended `id0 ALL` at 100010 still counts user 0, offline from 100000 |
| P16 | the arms agree |

All 28,532 checks pass: `1500 cases: checksum
997880867, 28532 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100 queries from the
LCG, each 50 users and 1000 events generated in
nondecreasing time by the harness generator
(eight draws per event, `OFFLINE` only for a user
online then), folding every count into the
checksum. Every implementation prints
`100 queries: checksum 240563226`; that sink was
verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed
region for every implementation.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load
average about 2.3 with sibling katas running, so
the medians are soft), one warmup run then
medians of 5 runs (Python median of 3): Kara
184 ms, Rust 72 ms, C 80 ms, Python 986 ms.
The Go mirror is written but untested -- no Go
toolchain on this machine.
