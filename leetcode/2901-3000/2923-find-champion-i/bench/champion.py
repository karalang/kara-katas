# LeetCode #2923: Find Champion I -- the bench's Python mirror (see
# champion.kara).


def find_champion(grid):
    n = len(grid)
    for i, row in enumerate(grid):
        if sum(row) == n - 1:
            return i
    return -1


def main():
    seed = 2923

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    count, rounds, n = 2000, 50, 100
    cases = []
    for _ in range(count):
        strength = list(range(n))
        for i in range(n - 1, 0, -1):
            j = next_random() % (i + 1)
            strength[i], strength[j] = strength[j], strength[i]
        cases.append([[1 if strength[i] > strength[j] else 0 for j in range(n)] for i in range(n)])
    check = 0
    for rnd in range(rounds):
        for grid in cases:
            check = (check * 31 + find_champion(grid) + rnd) % 1000000007
    print(f"{count} tournaments of {n}, {rounds} rounds: checksum {check}")


main()
