#!/usr/bin/env python3
# LeetCode #3508 bench -- Python: the star arm
# (deque + triple set + per-destination timestamp
# list with head index and bisect search) on one
# router of limit 10000 driven through 1000000
# calls generated from the LCG (seed 3508), four
# draws per call: the kind is add 6/10, forward
# 2/10, get_count 2/10; the timestamp clock
# starts at 1 and advances by 0..2 on every
# call, so add timestamps are non-decreasing; an
# add names a source in 1..1000 and a destination
# in 1..64, and a get_count names a destination
# in 1..64 and the window ending at the clock,
# starting 0..4999 ticks earlier (clamped to 1).
# Every result folds into the checksum by
# (check * 131 + got % 1000000007) % 1000000007,
# tagged by kind: an add folds 11 for true and
# 10 for false; a forward folds 20 when empty,
# otherwise 21 then source, destination and
# timestamp; a get_count folds 30 then the count.
# Generation is inside the timed region for
# every implementation. The LCG is inlined in
# main; the draws are the same as the other
# mirrors.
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


def fold_check(check, got):
    return (check * 131 + got % 1000000007) % 1000000007


def main():
    seed = 3508
    check = 0
    clock = 1
    router = Router(10000)
    for _ in range(1000000):
        seed = (seed * 1103515245 + 12345) % 2147483648
        rk = seed // 65536
        seed = (seed * 1103515245 + 12345) % 2147483648
        ra = seed // 65536
        seed = (seed * 1103515245 + 12345) % 2147483648
        rb = seed // 65536
        seed = (seed * 1103515245 + 12345) % 2147483648
        rc = seed // 65536
        clock += rc % 3
        if rk % 10 < 6:
            ok = router.add_packet(
                1 + ra % 1000, 1 + rb % 64, clock)
            check = fold_check(check, 11 if ok else 10)
        elif rk % 10 < 8:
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
            check = fold_check(check, router.get_count(
                1 + rb % 64,
                max(clock - ra % 5000, 1), clock))
    print(f"1000000 ops: checksum {check}")


if __name__ == "__main__":
    main()
