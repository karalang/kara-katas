#!/usr/bin/env python3
# LeetCode #2590: Design a Todo List --
# Python mirror of the star arm: tasks grouped by owner
# in a dict of lists, in insertion order, ids from a
# single counter starting at 1. Queries sort the owner's
# unfinished tasks by (due date, id); completing scans
# only the named user's list, so another user's task, an
# unknown id and an already-completed task are no-ops.


class TodoList:
    def __init__(self):
        self.next_id = 1
        self.users = {}

    def add_task(self, user_id, desc, due, tags):
        task_id = self.next_id
        self.next_id += 1
        self.users.setdefault(user_id, []).append(
            [task_id, due, desc, list(tags), False])
        return task_id

    def get_all_tasks(self, user_id):
        open_tasks = [t for t in self.users.get(user_id, [])
                      if not t[4]]
        open_tasks.sort(key=lambda t: (t[1], t[0]))
        return [t[2] for t in open_tasks]

    def get_tasks_for_tag(self, user_id, tag):
        open_tasks = [t for t in self.users.get(user_id, [])
                      if not t[4] and tag in t[3]]
        open_tasks.sort(key=lambda t: (t[1], t[0]))
        return [t[2] for t in open_tasks]

    def complete_task(self, user_id, task_id):
        for task in self.users.get(user_id, []):
            if task[0] == task_id:
                task[4] = True


# ---- test harness ---------------------------------------------------------
# The same encoded op sequences as the Kara harness:
# (kind, user, a, b, c), kind 0 add due a, description
# D<b>, tags P0..P3 by the bits of c; 1 get_all_tasks;
# 2 get_tasks_for_tag P<a>; 3 complete_task(user, a).
# Outputs fold by (check * 131 + value + 1) % 1000000007.

POOL = [f"D{i}" for i in range(20)]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def fold(check, value):
    return (check * 131 + value + 1) % 1000000007


def tags_of(mask):
    return [f"P{t}" for t in range(4) if mask >> t & 1]


def drive(ops):
    todo = TodoList()
    check = 0
    total = 0
    for kind, user, a, b, c in ops:
        check = fold(check, kind + 10)
        if kind == 0:
            task_id = todo.add_task(user, POOL[b], a, tags_of(c))
            check = fold(check, task_id)
            total += task_id
        elif kind == 1:
            got = todo.get_all_tasks(user)
            check = fold(check, len(got))
            total += len(got)
            for desc in got:
                check = fold(check, POOL.index(desc))
        elif kind == 2:
            got = todo.get_tasks_for_tag(user, f"P{a}")
            check = fold(check, len(got))
            total += len(got)
            for desc in got:
                check = fold(check, POOL.index(desc))
        else:
            todo.complete_task(user, a)
            check = fold(check, 0)
    return check, total


def random_ops(seed):
    seed, r = next_random(seed)
    ops = []
    for _ in range(1 + r % 40):
        seed, rk = next_random(seed)
        seed, ru = next_random(seed)
        seed, ra = next_random(seed)
        seed, rb = next_random(seed)
        seed, rc = next_random(seed)
        user = 1 + ru % 5
        if rk % 10 < 5:
            ops.append((0, user, 1 + ra % 20, rb % 20, rc % 16))
        elif rk % 10 < 7:
            ops.append((1, user, 0, 0, 0))
        elif rk % 10 == 7:
            ops.append((2, user, ra % 4, 0, 0))
        else:
            ops.append((3, user, 1 + ra % 15, 0, 0))
    return seed, ops


def show(names):
    return "[" + ",".join(names) + "]"


def main():
    todo = TodoList()
    parts = []
    parts.append(str(todo.add_task(1, "Task1", 50, [])))
    parts.append(str(todo.add_task(1, "Task2", 100, ["P1"])))
    parts.append(show(todo.get_all_tasks(1)))
    parts.append(show(todo.get_all_tasks(5)))
    parts.append(str(todo.add_task(1, "Task3", 30, ["P1"])))
    parts.append(show(todo.get_tasks_for_tag(1, "P1")))
    todo.complete_task(5, 1)
    todo.complete_task(1, 2)
    parts.append(show(todo.get_tasks_for_tag(1, "P1")))
    parts.append(show(todo.get_all_tasks(1)))
    print(" ".join(parts))
    todo = TodoList()
    parts = []
    parts.append(str(todo.add_task(1, "B", 10, ["P1", "P1"])))
    parts.append(str(todo.add_task(2, "A", 10, ["P1"])))
    parts.append(str(todo.add_task(1, "C", 10, [])))
    parts.append(show(todo.get_all_tasks(1)))
    parts.append(show(todo.get_tasks_for_tag(1, "P1")))
    todo.complete_task(1, 99)
    todo.complete_task(2, 1)
    todo.complete_task(1, 1)
    todo.complete_task(1, 1)
    parts.append(show(todo.get_all_tasks(1)))
    parts.append(show(todo.get_all_tasks(2)))
    parts.append(show(todo.get_tasks_for_tag(2, "P9")))
    parts.append(show(todo.get_all_tasks(7)))
    parts.append(show(todo.get_tasks_for_tag(7, "P1")))
    todo.complete_task(7, 1)
    parts.append(str(todo.add_task(7, "Solo", 1, [])))
    parts.append(show(todo.get_all_tasks(7)))
    print(" ".join(parts))
    alphabet = [
        (0, 1, 20, 0, 1), (0, 1, 10, 1, 2),
        (0, 2, 10, 2, 1), (0, 2, 30, 3, 3),
        (1, 1, 0, 0, 0), (1, 2, 0, 0, 0),
        (2, 1, 0, 0, 0), (3, 1, 1, 0, 0),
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
    seed = 2590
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
