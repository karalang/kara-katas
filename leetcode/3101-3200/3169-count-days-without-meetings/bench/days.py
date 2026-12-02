# Mirror of days.kara's bench (the ★ arm).


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def value(top, seed):
    return 1 + (next_random(seed) * 32768 + next_random(seed)) % top


def count_days(days, meetings):
    free = 0
    covered = 0
    for start, end in sorted(meetings):
        if start > covered + 1:
            free += start - covered - 1
        covered = max(covered, end)
    return free + days - covered


def main():
    seed = [3169]
    longest = [1000, 10000, 100000, 1000000]
    cases = []
    for c in range(16):
        meetings = []
        for _ in range(100000):
            start = value(1000000000, seed)
            end = min(start + value(longest[c % 4], seed) - 1, 1000000000)
            meetings.append((start, end))
        cases.append(meetings)
    total = 0
    check = 0
    for _ in range(2):
        for meetings in cases:
            free = count_days(1000000000, meetings)
            total += free
            check = (check * 31 + free) % 1000000007
    print(f"16 cases of 100000 meetings, 2 rounds: {total} free days, checksum {check}")


main()
