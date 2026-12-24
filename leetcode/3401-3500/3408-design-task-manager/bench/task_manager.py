#!/usr/bin/env python3
# LeetCode #3408 bench -- Python: the star arm (truth
# in a dict, lazy heap of (-priority, -taskId)) on
# 20 random cases from the LCG: 1..16384 initial
# tasks each (taskIds 0..n-1, users 0..999, priorities
# 0..999999), then n further calls -- edit (3/10) and
# rmv (2/10) naming an initial taskId, which may
# already be gone, add (2/10) of a fresh taskId, and
# exec_top (3/10) -- then a full drain. Every exec_top
# result folds into the checksum by
# (check * 131 + got) % 1000000007. Generation is
# inside the timed region for every implementation.


import heapq


class TaskManager:
    def __init__(self, tasks):
        self.info = {}
        self.heap = []
        for user_id, task_id, priority in tasks:
            self.add(user_id, task_id, priority)

    def add(self, user_id, task_id, priority):
        self.info[task_id] = (user_id, priority)
        heapq.heappush(self.heap, (-priority, -task_id))

    def edit(self, task_id, new_priority):
        if task_id in self.info:
            self.add(self.info[task_id][0], task_id,
                     new_priority)

    def rmv(self, task_id):
        self.info.pop(task_id, None)

    def exec_top(self):
        while self.heap:
            neg_priority, neg_task = heapq.heappop(self.heap)
            current = self.info.get(-neg_task)
            if current is not None and \
                    current[1] == -neg_priority:
                del self.info[-neg_task]
                return current[0]
        return -1


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def fold(check, got):
    return (check * 131 + got) % 1000000007


def main():
    seed = 3408
    check = 0
    for _ in range(20):
        seed, r = next_random(seed)
        n = 1 + r % 16384
        tasks = []
        for task_id in range(n):
            seed, r = next_random(seed)
            user = r % 1000
            seed, r = next_random(seed)
            tasks.append((user, task_id, r % 1000000))
        tm = TaskManager(tasks)
        added = 0
        for _ in range(n):
            seed, rk = next_random(seed)
            seed, ra = next_random(seed)
            seed, rb = next_random(seed)
            if rk % 10 < 3:
                tm.edit(ra % n, rb % 1000000)
            elif rk % 10 < 5:
                tm.rmv(ra % n)
            elif rk % 10 < 7:
                tm.add(ra % 1000, n + added, rb % 1000000)
                added += 1
            else:
                check = fold(check, tm.exec_top())
        while True:
            got = tm.exec_top()
            check = fold(check, got)
            if got == -1:
                break
    print(f"20 random cases: checksum {check}")


if __name__ == "__main__":
    main()
