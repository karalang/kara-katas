# LeetCode #3096 -- the ★ arm's mirror: the run's total of +1 and -1,
# then Alice's running score against the total minus it.


def minimum_levels(possible):
    total = sum(2 * p - 1 for p in possible)
    alice = 0
    for i in range(len(possible) - 1):
        alice += 2 * possible[i] - 1
        if alice > total - alice:
            return i + 1
    return -1


def main():
    print(f"{minimum_levels([1, 0, 1, 0])} {minimum_levels([1, 1, 1, 1, 1])} {minimum_levels([0, 0])}")
    seed = 3096

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    late = [0 if i < 1000 else 1 for i in range(4000)]
    early = late[::-1]
    print(f"{minimum_levels(late)} {minimum_levels(early)}")
    total = 0
    check = 0
    for _ in range(20000):
        n = 2 + nr() % 39
        chance = 1 + nr() % 3
        possible = [1 if nr() % 4 < chance else 0 for _ in range(n)]
        levels = minimum_levels(possible)
        total += levels
        check = (check * 31 + levels + 1) % 1000000007
    print(f"20000 random runs: answer sum {total}, checksum {check}")


main()
