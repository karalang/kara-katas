# LeetCode #3075 -- the ★ arm's mirror: the happiest k, chosen happiest
# first, each worth its happiness less its turn and never below 0.


def maximum_happiness_sum(happiness, k):
    ordered = sorted(happiness, reverse=True)
    total = 0
    for i in range(k):
        total += max(ordered[i] - i, 0)
    return total


def main():
    seed = 3075

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    print(f"{maximum_happiness_sum([1, 2, 3], 2)} {maximum_happiness_sum([1, 1, 1, 1], 2)} {maximum_happiness_sum([2, 3, 4, 5], 1)}")
    flat = [100000000] * 200000
    stairs = list(range(1, 200001))
    print(f"{maximum_happiness_sum(flat, 200000)} {maximum_happiness_sum(stairs, 200000)}")
    total = 0
    check = 0
    for _ in range(20000):
        top = [3, 20, 100000000][nr() % 3]
        n = 1 + nr() % 40
        happiness = []
        for _ in range(n):
            hi = nr()
            lo = nr()
            happiness.append(1 + (hi * 32768 + lo) % top)
        k = 1 + nr() % n
        s = maximum_happiness_sum(happiness, k)
        total += s
        check = (check * 31 + s) % 1000000007
    print(f"20000 random cases: happiness sum {total}, checksum {check}")


main()
