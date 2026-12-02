# Mirror of days.kara (the ★ arm): the meetings sorted by start, the
# gaps before each one and after the last added up.


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def value(top, seed):
    return 1 + (next_random(seed) * 32768 + next_random(seed)) % top


def draw(days, m, longest, seed):
    meetings = []
    for _ in range(m):
        start = value(days, seed)
        end = min(start + value(longest, seed) - 1, days)
        meetings.append((start, end))
    return meetings


def count_days(days, meetings):
    free = 0
    covered = 0
    for start, end in sorted(meetings):
        if start > covered + 1:
            free += start - covered - 1
        covered = max(covered, end)
    return free + days - covered


def main():
    answers = [
        count_days(10, [(5, 7), (1, 3), (9, 10)]),
        count_days(5, [(2, 4), (1, 3)]),
        count_days(6, [(1, 6)]),
        count_days(1000000000, [(1, 1000000000)]),
        count_days(1000000000, [(1, 1)]),
    ]
    print("[" + ", ".join(map(str, answers)) + "]")
    seed = [3169]
    line = []
    for longest in [10000, 100000, 10000000]:
        line.append(count_days(1000000000, draw(1000000000, 100000, longest, seed)))
    print("[" + ", ".join(map(str, line)) + "]")
    total = 0
    check = 0
    for _ in range(3000):
        days = 1 + next_random(seed) % 30
        m = 1 + next_random(seed) % 6
        free = count_days(days, draw(days, m, 8, seed))
        total += free
        check = (check * 31 + free) % 1000000007
    print(f"3000 random cases: {total} free days, checksum {check}")


main()
