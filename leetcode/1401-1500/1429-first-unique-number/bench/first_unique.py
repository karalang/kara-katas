#!/usr/bin/env python3
# LeetCode #1429 bench -- Python: the star arm (counts dict + lazy
# deque) on 100000 init values and 100000 adds from 0..10000, showing
# every 10 adds, LCG-drawn.

from collections import deque


class FirstUnique:
    def __init__(self):
        self.counts = {}
        self.queue = deque()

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


def main():
    seed = 1429
    fu = FirstUnique()
    for _ in range(100000):
        seed = (seed * 1103515245 + 12345) % 2147483648
        fu.add((seed // 65536) % 10000)
    check = 0
    for i in range(100000):
        seed = (seed * 1103515245 + 12345) % 2147483648
        fu.add((seed // 65536) % 10000)
        if (i + 1) % 10 == 0:
            check = (check * 131 + fu.show_first_unique() + 1) % 1000000007
    print(f"100000 init, 100000 adds, show every 10: checksum {check}")


if __name__ == "__main__":
    main()
