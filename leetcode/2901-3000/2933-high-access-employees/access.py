# LeetCode #2933: High-Access Employees -- the Python mirror of the ★ arm
# (access.kara): minutes grouped by name, sorted, and three consecutive
# accesses within less than 60 minutes looked for.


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


def show(names):
    return "[" + ", ".join(names) + "]"


def sorted_answer(access_times):
    return sorted(find_high_access_employees(access_times))


def main():
    seed = 2933

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    one = [["a", "0549"], ["b", "0457"], ["a", "0532"], ["a", "0621"], ["b", "0540"]]
    two = [["d", "0002"], ["c", "0808"], ["c", "0829"], ["e", "0215"], ["d", "1508"], ["d", "1444"], ["d", "1410"], ["c", "0809"]]
    three = [["cd", "1025"], ["ab", "1025"], ["cd", "1046"], ["cd", "1055"], ["ab", "1124"], ["ab", "1120"]]
    print(f"{show(sorted_answer(one))} {show(sorted_answer(two))} {show(sorted_answer(three))}")
    letters = "abc"
    found = 0
    check = 0
    for _ in range(5000):
        records = 1 + next_random() % 100
        people = 1 + next_random() % 8
        span = [1440, 60, 10][next_random() % 3]
        start = next_random() % (1440 - span + 1)
        names = []
        for _ in range(people):
            name = ""
            for _ in range(1 + next_random() % 3):
                name += letters[next_random() % 3]
            names.append(name)
        log = []
        for _ in range(records):
            minute = start + next_random() % span
            who = names[next_random() % people]
            log.append([who, f"{minute // 60:02}{minute % 60:02}"])
        answer = sorted_answer(log)
        found += len(answer)
        for name in answer:
            for c in name:
                check = (check * 31 + ord(c)) % 1000000007
            check = (check * 31 + 7) % 1000000007
        check = (check * 31 + 11) % 1000000007
    print(f"5000 random logs: {found} names found, checksum {check}")


main()
