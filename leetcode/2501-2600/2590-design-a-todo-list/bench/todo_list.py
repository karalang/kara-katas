#!/usr/bin/env python3
# LeetCode #2590 bench -- Python: the star arm (tasks
# grouped by owner in a dict of lists, queries sorting
# the owner's unfinished tasks) on 20 random cases
# from the LCG: 1..16384 adds each over 50 users, due
# dates 1..100000, descriptions from a 64-name pool, tags
# P0..P3 by mask; then every third task completed by its
# owner and every seventh (not already completed)
# attempted by the wrong user, then get_all and one tag
# query for each of the 50 users, results folded into the
# checksum by pool index.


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


POOL = [f"D{i}" for i in range(64)]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def fold(check, value):
    return (check * 131 + value + 1) % 1000000007


def tags_of(mask):
    return [f"P{t}" for t in range(4) if mask >> t & 1]


def main():
    seed = 2590
    check = 0
    for _ in range(20):
        seed, r = next_random(seed)
        n = 1 + r % 16384
        todo = TodoList()
        owners = []
        for _ in range(n):
            seed, r = next_random(seed)
            user = 1 + r % 50
            seed, r = next_random(seed)
            due = 1 + r % 100000
            seed, r = next_random(seed)
            code = r % 64
            seed, r = next_random(seed)
            mask = r % 16
            task_id = todo.add_task(user, POOL[code], due,
                                    tags_of(mask))
            check = fold(check, task_id)
            owners.append(user)
        for task_id in range(1, n + 1):
            if task_id % 3 == 0:
                todo.complete_task(owners[task_id - 1], task_id)
            elif task_id % 7 == 0:
                todo.complete_task(
                    owners[task_id - 1] % 50 + 1, task_id)
        for user in range(1, 51):
            got = todo.get_all_tasks(user)
            check = fold(check, len(got))
            for desc in got:
                check = fold(check, POOL.index(desc))
            tagged = todo.get_tasks_for_tag(user, f"P{user % 4}")
            check = fold(check, len(tagged))
            for desc in tagged:
                check = fold(check, POOL.index(desc))
    print(f"20 random cases: checksum {check}")


if __name__ == "__main__":
    main()
