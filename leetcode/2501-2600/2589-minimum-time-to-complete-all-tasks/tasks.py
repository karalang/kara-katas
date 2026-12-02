# LeetCode #2589: Minimum Time to Complete All Tasks -- Python mirror of
# the ★ arm (tasks.kara): sort by end, count the on seconds in each
# window, and turn on the rest from the end backwards.


def find_minimum_time(tasks):
    order = sorted(tasks, key=lambda t: t[1])
    last = order[-1][1]
    on = [False] * (last + 1)
    total = 0
    for start, end, duration in order:
        need = duration
        for t in range(start, end + 1):
            if on[t]:
                need -= 1
        t = end
        while need > 0:
            if not on[t]:
                on[t] = True
                need -= 1
                total += 1
            t -= 1
    return total


# ---- test harness ---------------------------------------------------------

seed = 2589


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_tasks(count, last):
    tasks = []
    for _ in range(count):
        end = next_random() % last + 1
        start = next_random() % end + 1
        duration = next_random() % (end - start + 1) + 1
        tasks.append([start, end, duration])
    return tasks


def show(tasks):
    return "[" + ", ".join("[" + ", ".join(str(x) for x in t) + "]" for t in tasks) + "]"


def main():
    fixed = [
        [[2, 3, 1], [4, 5, 1], [1, 5, 2]],
        [[1, 3, 2], [2, 5, 3], [5, 6, 2]],
        [[1, 1, 1]],
        [[1, 5, 5], [2, 3, 1]],
        [[1, 10, 1], [1, 10, 1], [1, 10, 1]],
        [[1, 2, 1], [3, 4, 1], [5, 6, 1]],
    ]
    for tasks in fixed:
        print(f"{show(tasks)} -> {find_minimum_time(tasks)}")
    shared = [[k, 2000, 1] for k in range(1, 2001)]
    print(f"2000 tasks ending at 2000 -> {find_minimum_time(shared)}")
    for count, most, last in [(2000, 8, 20), (20, 300, 300)]:
        total = 0
        check = 0
        for _ in range(count):
            n = next_random() % most + 1
            answer = find_minimum_time(random_tasks(n, last))
            total += answer
            check = (check * 31 + answer) % 1000000007
        print(f"{count} lists of up to {most} tasks ending by {last}: total {total}, checksum {check}")


main()
