# LeetCode #3075 bench -- the ★ arm: the happiest k, chosen happiest
# first, each worth its happiness less its turn and never below 0.


def maximum_happiness_sum(happiness, k):
    ordered = sorted(happiness, reverse=True)
    total = 0
    for i in range(k):
        total += max(ordered[i] - i, 0)
    return total


def main():
    count, size, rounds = 20, 200000, 4
    seed = 3075

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = []
    for _ in range(count):
        happiness = []
        for _ in range(size):
            hi = nr()
            lo = nr()
            happiness.append(1 + (hi * 32768 + lo) % 100000000)
        k = 1 + nr() % size
        cases.append((happiness, k))
    check = 0
    for rnd in range(rounds):
        for happiness, k in cases:
            check = (check * 31 + maximum_happiness_sum(happiness, k) % 1000000007 + rnd) % 1000000007
    print(f"{count} cases of {size} children, {rounds} rounds: checksum {check}")


main()
