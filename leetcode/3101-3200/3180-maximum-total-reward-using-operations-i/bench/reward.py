# Mirror of reward.kara's bench (the ★ arm).


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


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


def main():
    seed = [3180]
    arrays = []
    for _ in range(64):
        arrays.append([1 + next_random(seed) % 2000 for _ in range(2000)])
    total = 0
    check = 0
    for values in arrays:
        reward = max_total_reward(list(values))
        total += reward
        check = (check * 31 + reward) % 1000000007
    print(f"64 arrays of 2000 values: reward sum {total}, checksum {check}")


main()
