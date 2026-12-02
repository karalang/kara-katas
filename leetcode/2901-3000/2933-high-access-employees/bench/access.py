# LeetCode #2933: High-Access Employees -- the bench's Python mirror
# (access.kara here): the ★ arm, minutes grouped by name and sorted, over
# the same 20000 logs.

seed = 2933


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def find_high_access_employees(access_times):
    by_name = {}
    for name, time in access_times:
        by_name.setdefault(name, []).append(int(time[0:2]) * 60 + int(time[2:4]))
    high = []
    for name, times in by_name.items():
        times.sort()
        if any(times[i] - times[i - 2] < 60 for i in range(2, len(times))):
            high.append(name)
    return high


def main():
    count, rounds = 20000, 5
    letters = "abcdefghijklmnopqrstuvwxyz"
    logs = []
    for c in range(count):
        names = []
        for _ in range(10):
            name = ""
            for _ in range(1 + next_random() % 10):
                name += letters[next_random() % 26]
            names.append(name)
        span = 1440 if c % 2 == 0 else 60
        start = next_random() % (1440 - span + 1)
        log = []
        for _ in range(100):
            minute = start + next_random() % span
            log.append([names[next_random() % 10], f"{minute // 60:02}{minute % 60:02}"])
        logs.append(log)
    found = 0
    check = 0
    for rnd in range(rounds):
        for log in logs:
            high = find_high_access_employees(log)
            found += len(high)
            check = (check * 31 + sum(len(h) for h in high) + rnd) % 1000000007
    print(f"{count} logs of 100, {rounds} rounds: {found} names found, checksum {check}")


main()
