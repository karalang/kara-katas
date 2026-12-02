# Mirror of reward.kara (the ★ arm) and its harness. Python's integers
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


def draw(seed):
    r = next_random(seed) * 32768
    return r + next_random(seed)


def main():
    examples = [
        [1, 1, 3, 3],
        [1, 6, 4, 3, 2],
        [5],
        [7, 7, 7, 7],
        [1, 2, 4, 8, 16, 32, 64, 128],
    ]
    answers = [max_total_reward(list(values)) for values in examples]
    print("[" + ", ".join(str(a) for a in answers) + "]")
    seed = [3181]
    big = []
    spread = [1 + draw(seed) % 50000 for _ in range(50000)]
    big.append(max_total_reward(spread))
    even = [2 + 2 * (draw(seed) % 25000) if i < 2000 else 2 for i in range(50000)]
    big.append(max_total_reward(even))
    small = [1 + next_random(seed) % 100 for _ in range(50000)]
    big.append(max_total_reward(small))
    print("[" + ", ".join(str(b) for b in big) + "]")
    total = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random(seed) % 12
        values = [1 + next_random(seed) % 200 for _ in range(n)]
        reward = max_total_reward(values)
        total += reward
        check = (check * 31 + reward) % 1000000007
    print(f"3000 random arrays: reward sum {total}, checksum {check}")


main()
