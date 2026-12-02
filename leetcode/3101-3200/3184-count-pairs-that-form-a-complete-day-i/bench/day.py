# Mirror of day.kara's bench (the ★ arm).


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def count_complete_day_pairs(hours):
    n = len(hours)
    pairs = 0
    for i in range(n):
        for j in range(i + 1, n):
            if (hours[i] + hours[j]) % 24 == 0:
                pairs += 1
    return pairs


def main():
    seed = [3184]
    arrays = []
    for _ in range(15000):
        hours = []
        for _ in range(100):
            r = next_random(seed) * 32768
            r += next_random(seed)
            hours.append(1 + r % 1000000000)
        arrays.append(hours)
    total = 0
    check = 0
    for hours in arrays:
        pairs = count_complete_day_pairs(hours)
        total += pairs
        check = (check * 31 + pairs) % 1000000007
    print(f"15000 arrays of 100 hours: pair sum {total}, checksum {check}")


main()
