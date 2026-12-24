#!/usr/bin/env python3
# LeetCode #3408: Design Task Manager -- Python mirror
# of the star arm: the truth in a dict
# taskId -> (userId, priority), and a heap of
# (-priority, -taskId) entries allowed to go stale
# (heapq pops smallest, so both fields negate; the
# order is highest priority, ties to the larger
# taskId). edit and a duplicate add push a fresh entry
# and update the dict; rmv only deletes from the dict;
# exec_top pops until the top entry still matches the
# dict. A stale entry that matches again names the
# same key as the live one and is harmless, exactly as
# in the Kara arm. Outside the stated guarantees: a
# duplicate add replaces, an unknown edit/rmv is a
# no-op.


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
            task_id = -neg_task
            current = self.info.get(task_id)
            if current is not None and \
                    current[1] == -neg_priority:
                del self.info[task_id]
                return current[0]
        return -1


# ---- test harness ---------------------------------------------------------
# Same encoding as the Kara harness: ops (kind, a, b, c),
# kind 0 add(a, b, c), 1 edit(a, b), 2 rmv(a),
# 3 exec_top(); checksum (check * 131 + got) % 1000000007
# folding kind + 10 then the exec result; total is the
# sum of (returned userId + 1) over exec_top calls.


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def fold(check, got):
    return (check * 131 + got) % 1000000007


def drive(ops):
    tm = TaskManager([])
    check = 0
    total = 0
    for kind, a, b, c in ops:
        check = fold(check, kind + 10)
        if kind == 0:
            tm.add(a, b, c)
        elif kind == 1:
            tm.edit(a, b)
        elif kind == 2:
            tm.rmv(a)
        else:
            got = tm.exec_top()
            check = fold(check, got)
            total += got + 1
    return check, total


def random_ops(seed):
    seed, r = next_random(seed)
    n = 1 + r % 40
    ops = []
    for _ in range(n):
        seed, rk = next_random(seed)
        seed, ra = next_random(seed)
        seed, rb = next_random(seed)
        seed, rc = next_random(seed)
        if rk % 10 < 4:
            ops.append((0, ra % 6, rb % 13, rc % 21))
        elif rk % 10 < 6:
            ops.append((1, ra % 13, rb % 21, 0))
        elif rk % 10 == 6:
            ops.append((2, ra % 13, 0, 0))
        else:
            ops.append((3, 0, 0, 0))
    return seed, ops


def main():
    tm = TaskManager([(1, 101, 10), (2, 102, 20),
                      (3, 103, 15)])
    parts = []
    tm.add(4, 104, 5)
    tm.edit(102, 8)
    parts.append(str(tm.exec_top()))
    tm.rmv(101)
    tm.add(5, 105, 15)
    parts.append(str(tm.exec_top()))
    print(" ".join(parts))
    tm = TaskManager([(0, 0, 0), (7, 1, 5), (8, 2, 9),
                      (9, 3, 9)])
    parts = []
    parts.append(str(tm.exec_top()))
    tm.edit(1, 9)
    parts.append(str(tm.exec_top()))
    tm.add(10, 4, 9)
    parts.append(str(tm.exec_top()))
    tm.rmv(0)
    tm.add(11, 0, 0)
    parts.append(str(tm.exec_top()))
    parts.append(str(tm.exec_top()))
    parts.append(str(tm.exec_top()))
    tm.edit(99, 100)
    tm.rmv(99)
    tm.add(12, 5, 1000000000)
    tm.add(13, 5, 1)
    parts.append(str(tm.exec_top()))
    parts.append(str(tm.exec_top()))
    print(" ".join(parts))
    alphabet = [
        (0, 1, 101, 10), (0, 2, 102, 10),
        (0, 3, 103, 20), (1, 101, 20, 0),
        (1, 102, 0, 0), (2, 103, 0, 0),
        (3, 0, 0, 0), (3, 0, 0, 0),
    ]
    check = 0
    total = 0
    for code in range(32768):
        ops = []
        rest = code
        for _ in range(5):
            ops.append(alphabet[rest % 8])
            rest //= 8
        got, summed = drive(ops)
        check = fold(check, got)
        total += summed
    print(f"big sweep: 32768 sequences, {total} in all, "
          f"checksum {check}")
    seed = 3408
    check = 0
    total = 0
    for _ in range(2000):
        seed, ops = random_ops(seed)
        got, summed = drive(ops)
        check = fold(check, got)
        total += summed
    print(f"2000 random sequences: {total} in all, "
          f"checksum {check}")


if __name__ == "__main__":
    main()
