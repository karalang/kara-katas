"""LeetCode #2611: Mice and Cheese -- the ★ arm in Python, benched: every
cheese to the second mouse, the k largest gains moved to the first, and
the same workload as cheese.kara."""


def mice_and_cheese(reward1, reward2, k):
    total = 0
    gains = []
    for a, b in zip(reward1, reward2):
        total += b
        gains.append(a - b)
    gains.sort()
    for gain in gains[::-1][:k]:
        total += gain
    return total


def main():
    seed = 2611

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    def wide():
        hi = next_random()
        return hi * 32768 + next_random()

    n = 100000
    reward1 = [next_random() % 1000 + 1 for _ in range(n)]
    reward2 = [next_random() % 1000 + 1 for _ in range(n)]
    check = 0
    for p in range(100):
        for _ in range(10):
            i = wide() % n
            reward1[i] = next_random() % 1000 + 1
            reward2[i] = next_random() % 1000 + 1
        k = wide() % (n + 1)
        check = (check * 31 + mice_and_cheese(reward1, reward2, k) + p) % 1000000007
    print(f"100 passes over 100000 cheeses: checksum {check}")


if __name__ == "__main__":
    main()
