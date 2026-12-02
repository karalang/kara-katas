# Mirror of day.kara (the ★ arm) and its harness.


def count_complete_day_pairs(hours):
    n = len(hours)
    pairs = 0
    for i in range(n):
        for j in range(i + 1, n):
            if (hours[i] + hours[j]) % 24 == 0:
                pairs += 1
    return pairs


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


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
    days = [24 * d for d in range(1, 101)]
    print(count_complete_day_pairs(days))
    seed = [3184]
    total = 0
    check = 0
    for t in range(20000):
        n = 1 + next_random(seed) % 100
        hours = []
        for _ in range(n):
            if t % 2 == 0:
                r = next_random(seed) * 32768
                r += next_random(seed)
                hours.append(1 + r % 1000000000)
            else:
                hours.append(1 + next_random(seed) % 48)
        pairs = count_complete_day_pairs(hours)
        total += pairs
        check = (check * 31 + pairs) % 1000000007
    print(f"20000 random arrays: pair sum {total}, checksum {check}")


main()
