#!/usr/bin/env python3
# LeetCode #3508: Implement Router -- Python
# mirror of the star arm: a deque of stored
# packets, a set of the same triples for the
# duplicate check, and per destination a list of
# stored timestamps with a head index marking
# departures. Add timestamps are non-decreasing,
# so each destination's timestamps are sorted
# and get_count is two bisect searches, the
# lower one raised to the head index. A
# destination's list is compacted once the head
# passes 1024 and half the list.
from bisect import bisect_left, bisect_right
from collections import deque


class Router:
    def __init__(self, memory_limit):
        self.limit = memory_limit
        self.queue = deque()
        self.present = set()
        self.by_dest = {}

    def _drop_oldest(self):
        packet = self.queue.popleft()
        self.present.remove(packet)
        entry = self.by_dest[packet[1]]
        entry[1] += 1
        if entry[1] >= 1024 and \
                entry[1] * 2 >= len(entry[0]):
            entry[0] = entry[0][entry[1]:]
            entry[1] = 0
        return packet

    def add_packet(self, source, destination,
                   timestamp):
        if self.limit <= 0:
            return False
        packet = (source, destination, timestamp)
        if packet in self.present:
            return False
        if len(self.queue) >= self.limit:
            self._drop_oldest()
        self.queue.append(packet)
        self.present.add(packet)
        entry = self.by_dest.setdefault(
            destination, [[], 0])
        entry[0].append(timestamp)
        return True

    def forward_packet(self):
        if not self.queue:
            return []
        return list(self._drop_oldest())

    def get_count(self, destination, start_time,
                  end_time):
        entry = self.by_dest.get(destination)
        if entry is None:
            return 0
        times, head = entry
        lo = max(bisect_left(times, start_time), head)
        hi = bisect_right(times, end_time)
        return max(0, hi - lo)


# ---- test harness ---------------------------------------------------------
# The harness encodes a call sequence as ops
# (kind, a, b, c): kind 0 is add_packet(a, b, c),
# kind 1 is forward_packet() and kind 2 is
# get_count(a, b, c). Every result folds into a
# checksum by (check * 131 + got % 1000000007)
# % 1000000007, tagged by kind: an add folds 11
# for true and 10 for false; a forward folds 20
# when empty, otherwise 21 then source,
# destination and timestamp; a get_count folds
# 30 then the count.


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def fold_check(check, got):
    return (check * 131 + got % 1000000007) % 1000000007


def packet_text(p):
    if not p:
        return "[]"
    return f"[{p[0]},{p[1]},{p[2]}]"


def drive(ops, limit, check):
    router = Router(limit)
    for kind, a, b, c in ops:
        if kind == 0:
            ok = router.add_packet(a, b, c)
            check = fold_check(check, 11 if ok else 10)
        elif kind == 1:
            p = router.forward_packet()
            if not p:
                check = fold_check(check, 20)
            else:
                check = fold_check(check, 21)
                check = fold_check(check, p[0])
                check = fold_check(check, p[1])
                check = fold_check(check, p[2])
        else:
            check = fold_check(check, 30)
            check = fold_check(
                check, router.get_count(a, b, c))
    return check


# a random sequence: a limit in 2..9 drawn first,
# then 60 calls, four draws per call whatever the
# kind. The kind is add 6/10, forward 2/10,
# get_count 2/10. Sources come from a pool of 6
# and destinations from a pool of 4, and the
# timestamp clock starts at 1 and advances by
# 0..2 on every call, so add timestamps are
# non-decreasing and duplicates, evictions and
# forwards are all common. A get_count names a
# pooled destination and the window ending at
# the current clock, starting 0..19 ticks
# earlier (clamped to 1).
def random_ops(seed):
    seed, r = next_random(seed)
    limit = 2 + r % 8
    ops = []
    clock = 1
    for _ in range(60):
        seed, rk = next_random(seed)
        seed, ra = next_random(seed)
        seed, rb = next_random(seed)
        seed, rc = next_random(seed)
        clock += rc % 3
        if rk % 10 < 6:
            ops.append((0, 1 + ra % 6, 1 + rb % 4,
                        clock))
        elif rk % 10 < 8:
            ops.append((1, 0, 0, 0))
        else:
            start = max(clock - ra % 20, 1)
            ops.append((2, 1 + rb % 4, start, clock))
    return seed, limit, ops


# the big case: 10000 formula-generated calls on
# a router of limit 100 -- kind by i % 10 (six
# adds, two forwards, two get_counts), sources
# striding through a pool of 12 and destinations
# through a pool of 6, the timestamp advancing
# every ten calls, and get_count windows
# covering the last 500 ticks
def big_ops():
    ops = []
    for i in range(10000):
        clock = 1 + i // 10
        if i % 10 < 6:
            ops.append((0, 1 + (i * 7) % 12,
                        1 + (i * 5) % 6, clock))
        elif i % 10 < 8:
            ops.append((1, 0, 0, 0))
        else:
            ops.append((2, 1 + (i * 5) % 6,
                        max(clock - 500, 1), clock))
    return ops


def main():
    # the two public examples, then the edges on a
    # router of limit 2: forward and get_count on
    # empty, a duplicate rejected without evicting,
    # eviction of the oldest at the limit, the
    # evicted triple re-added at the same timestamp,
    # counts at and outside the stored timestamp,
    # an unknown destination, FIFO forwards down to
    # empty; then the constraint bounds
    parts = []
    router = Router(3)
    parts.append(str(router.add_packet(1, 4, 90)).lower())
    parts.append(str(router.add_packet(2, 5, 90)).lower())
    parts.append(str(router.add_packet(1, 4, 90)).lower())
    parts.append(str(router.add_packet(3, 5, 95)).lower())
    parts.append(str(router.add_packet(4, 5, 105)).lower())
    parts.append(packet_text(router.forward_packet()))
    parts.append(str(router.add_packet(5, 2, 110)).lower())
    parts.append(str(router.get_count(5, 100, 110)))
    router = Router(2)
    parts.append(str(router.add_packet(7, 4, 90)).lower())
    parts.append(packet_text(router.forward_packet()))
    parts.append(packet_text(router.forward_packet()))
    router = Router(2)
    parts.append(packet_text(router.forward_packet()))
    parts.append(str(router.get_count(5, 1, 100)))
    parts.append(str(router.add_packet(1, 5, 10)).lower())
    parts.append(str(router.add_packet(1, 5, 10)).lower())
    parts.append(str(router.add_packet(2, 5, 10)).lower())
    parts.append(str(router.add_packet(3, 5, 10)).lower())
    parts.append(str(router.add_packet(1, 5, 10)).lower())
    parts.append(str(router.get_count(5, 10, 10)))
    parts.append(str(router.get_count(5, 11, 20)))
    parts.append(str(router.get_count(9, 1, 100)))
    parts.append(packet_text(router.forward_packet()))
    parts.append(packet_text(router.forward_packet()))
    parts.append(packet_text(router.forward_packet()))
    parts.append(str(router.get_count(5, 1, 100)))
    router = Router(2)
    parts.append(str(router.add_packet(
        200000, 200000, 1000000000)).lower())
    parts.append(str(router.get_count(
        200000, 1000000000, 1000000000)))
    parts.append(packet_text(router.forward_packet()))
    print(" ".join(parts))
    check = drive(big_ops(), 100, 0)
    print(f"big: 10000 ops, checksum {check}")
    seed = 3508
    check = 0
    for _ in range(200):
        seed, limit, ops = random_ops(seed)
        check = drive(ops, limit, check)
    print(f"200 random sequences: checksum {check}")


if __name__ == "__main__":
    main()
