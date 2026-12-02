# LeetCode #3096 bench -- the ★ arm's mirror: the run's total of +1 and
# -1, then Alice's running score against the total minus it.


def minimum_levels(possible):
    total = sum(2 * p - 1 for p in possible)
    alice = 0
    for i in range(len(possible) - 1):
        alice += 2 * possible[i] - 1
        if alice > total - alice:
            return i + 1
    return -1


def main():
    runs, n = 20, 1000000
    seed = 3096

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = []
    for r in range(runs):
        # possible with chance 40 to 78 in 100, rising with the run
        chance = 40 + 2 * r
        cases.append([1 if nr() % 100 < chance else 0 for _ in range(n)])
    check = 0
    for possible in cases:
        check = (check * 31 + minimum_levels(possible) + 1) % 1000000007
    print(f"{runs} runs of {n} levels: checksum {check}")


main()
