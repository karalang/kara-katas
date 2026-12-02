# Mirror of reward.kara's bench (the ★ arm). Python's integers
# are unbounded, so each word shifted left is masked back to 64 bits.

MASK = (1 << 64) - 1


def max_total_reward(values):
    values = sorted(set(values))
    largest = values[-1]
    words = (2 * largest + 63) // 64
    bits = [0] * (words + 1)
    bits[0] = 1
    for v in values:
        shift = v % 64
        for w in range((v + 63) // 64 - 1, -1, -1):
            word = bits[w]
            top = v - 64 * w
            if top < 64:
                word &= (1 << top) - 1
            to = w + v // 64
            bits[to] |= (word << shift) & MASK
            if shift > 0:
                bits[to + 1] |= word >> (64 - shift)
    w = words
    while bits[w] == 0:
        w -= 1
    return 64 * w + bits[w].bit_length() - 1


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    seed = [3181]
    arrays = []
    for _ in range(2):
        values = []
        for _ in range(50000):
            r = next_random(seed) * 32768
            r += next_random(seed)
            values.append(1 + r % 50000)
        arrays.append(values)
    total = 0
    check = 0
    for values in arrays:
        reward = max_total_reward(list(values))
        total += reward
        check = (check * 31 + reward) % 1000000007
    print(f"2 arrays of 50000 values: reward sum {total}, checksum {check}")


main()
