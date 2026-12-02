# Mirror of day.kara's bench (the ★ arm).


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def count_complete_day_pairs(hours):
    seen = [0] * 24
    pairs = 0
    for h in hours:
        r = h % 24
        pairs += seen[(24 - r) % 24]
        seen[r] += 1
    return pairs


def main():
    seed = [3185]
    arrays = []
    for _ in range(3):
        hours = []
        for _ in range(500000):
            r = next_random(seed) * 32768
            r += next_random(seed)
            hours.append(1 + r % 1000000000)
        arrays.append(hours)
    total = 0
    check = 0
    for _ in range(32):
        for hours in arrays:
            pairs = count_complete_day_pairs(hours)
            total += pairs
            check = (check * 31 + pairs) % 1000000007
    print(f"3 arrays of 500000 hours, 32 rounds: pair sum {total}, checksum {check}")


main()
