#!/usr/bin/env python3
# LeetCode #1429: First Unique Number -- Python mirror of the star arm:
# counts dict plus a queue with lazy skipping.

from collections import deque


class FirstUnique:
    def __init__(self, nums):
        self.counts = {}
        self.queue = deque()
        for value in nums:
            self.add(value)

    def add(self, value):
        count = self.counts.get(value, 0) + 1
        self.counts[value] = count
        if count == 1:
            self.queue.append(value)

    def show_first_unique(self):
        while self.queue:
            front = self.queue.popleft()
            if self.counts.get(front, 0) == 1:
                self.queue.appendleft(front)
                return front
        return -1


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def drawn_values(n, hi, seed):
    values = []
    for _ in range(n):
        seed, r = next_random(seed)
        values.append(r % hi)
    return values, seed


def main():
    fu = FirstUnique([2, 3, 5])
    shown = [fu.show_first_unique()]
    fu.add(5)
    shown.append(fu.show_first_unique())
    fu.add(2)
    shown.append(fu.show_first_unique())
    fu.add(3)
    shown.append(fu.show_first_unique())
    empty = FirstUnique([])
    shown.append(empty.show_first_unique())
    empty.add(7)
    shown.append(empty.show_first_unique())
    print(" ".join(map(str, shown)))
    seed = 1429
    init, seed = drawn_values(100000, 30000, seed)
    adds, seed = drawn_values(100000, 30000, seed)
    big = FirstUnique(init)
    big_check = 0
    for i, value in enumerate(adds):
        big.add(value)
        if (i + 1) % 1000 == 0:
            big_check = (big_check * 131 + big.show_first_unique() + 1) % 1000000007
    print(f"100000 init, 100000 adds, show every 1000: checksum {big_check}")
    check = 0
    shows = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = r % 11
        values, seed = drawn_values(n, 6, seed)
        case = FirstUnique(values)
        seed, r = next_random(seed)
        ops = r % 21
        for _ in range(ops):
            seed, r = next_random(seed)
            if r % 2 == 0:
                seed, r = next_random(seed)
                case.add(r % 6)
            else:
                shows += 1
                check = (check * 131 + case.show_first_unique() + 1) % 1000000007
    print(f"2000 random cases: {shows} shows, checksum {check}")


if __name__ == "__main__":
    main()
