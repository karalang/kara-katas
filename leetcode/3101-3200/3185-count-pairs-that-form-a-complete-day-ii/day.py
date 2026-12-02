# Mirror of day.kara (the ★ arm) and its harness.


def count_complete_day_pairs(hours):
    seen = [0] * 24
    pairs = 0
    for h in hours:
        r = h % 24
        pairs += seen[(24 - r) % 24]
        seen[r] += 1
    return pairs


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def wide_hour(seed):
    r = next_random(seed) * 32768
    r += next_random(seed)
    return 1 + r % 1000000000


def main():
    examples = [
        [12, 12, 30, 24, 24],
        [72, 48, 24, 3],
        [5],
        [1000000000, 1000000000],
        [12, 36, 60, 84],
    ]
    answers = [count_complete_day_pairs(hours) for hours in examples]
    print("[" + ", ".join(str(a) for a in answers) + "]")
    seed = [3185]
    days = [24 * d for d in range(1, 500001)]
    wide = [wide_hour(seed) for _ in range(500000)]
    narrow = [1 + next_random(seed) % 48 for _ in range(500000)]
    print(f"{count_complete_day_pairs(days)} {count_complete_day_pairs(wide)} {count_complete_day_pairs(narrow)}")
    total = 0
    check = 0
    for t in range(20000):
        n = 1 + next_random(seed) % 100
        hours = []
        for _ in range(n):
            if t % 2 == 0:
                hours.append(wide_hour(seed))
            else:
                hours.append(1 + next_random(seed) % 48)
        pairs = count_complete_day_pairs(hours)
        total += pairs
        check = (check * 31 + pairs) % 1000000007
    print(f"20000 random arrays: pair sum {total}, checksum {check}")


main()
