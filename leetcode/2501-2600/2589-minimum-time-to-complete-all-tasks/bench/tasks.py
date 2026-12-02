# LeetCode #2589: Minimum Time to Complete All Tasks -- the ★ arm in
# Python, benched: the same greedy over a list of on seconds and the same
# workload as tasks.kara.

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


seed = 2589


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_task():
    end = next_random() % 2000 + 1
    start = next_random() % end + 1
    duration = next_random() % (end - start + 1) + 1
    return [start, end, duration]


def main():
    lists = [[random_task() for _ in range(2000)] for _ in range(4)]
    count = len(lists)
    check = 0
    for pass_ in range(60):
        for l in range(count):
            at = next_random() % 2000
            lists[l][at] = random_task()
        start = check % count
        for i in range(count):
            check = (check * 31 + find_minimum_time(lists[(start + i) % count]) + pass_) % 1000000007
    print(f"60 passes over 4 lists of 2000 tasks: checksum {check}")


main()
