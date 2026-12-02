# Mirror of reward.kara (the ★ arm) and its harness.


def max_total_reward(values):
    values = sorted(values)
    largest = values[-1]
    reachable = [False] * (2 * largest)
    reachable[0] = True
    for v in values:
        for total in range(v - 1, -1, -1):
            if reachable[total]:
                reachable[total + v] = True
    for t in range(2 * largest - 1, -1, -1):
        if reachable[t]:
            return t


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    examples = [
        [1, 1, 3, 3],
        [1, 6, 4, 3, 2],
        [5],
        [7, 7, 7, 7],
        [1, 2, 4, 8, 16, 32],
    ]
    answers = [max_total_reward(list(values)) for values in examples]
    print("[" + ", ".join(str(a) for a in answers) + "]")
    seed = [3180]
    big = []
    for low, high in [(1, 2000), (1, 100), (1900, 2000)]:
        values = [low + next_random(seed) % (high - low + 1) for _ in range(2000)]
        big.append(max_total_reward(values))
    print("[" + ", ".join(str(b) for b in big) + "]")
    total = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random(seed) % 12
        values = [1 + next_random(seed) % 30 for _ in range(n)]
        reward = max_total_reward(values)
        total += reward
        check = (check * 31 + reward) % 1000000007
    print(f"3000 random arrays: reward sum {total}, checksum {check}")


main()
