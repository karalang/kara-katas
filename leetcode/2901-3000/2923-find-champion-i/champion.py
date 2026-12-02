# LeetCode #2923: Find Champion I -- the Python mirror of the ★ arm
# (champion.kara): the row whose ones add up to n - 1.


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

    def tournament(n):
        strength = list(range(n))
        for i in range(n - 1, 0, -1):
            j = next_random() % (i + 1)
            strength[i], strength[j] = strength[j], strength[i]
        return [[1 if strength[i] > strength[j] else 0 for j in range(n)] for i in range(n)]

    print(f"{find_champion([[0, 1], [0, 0]])} {find_champion([[0, 0, 1], [1, 0, 1], [0, 0, 0]])}")
    total = 0
    check = 0
    for _ in range(20000):
        n = 2 + next_random() % 99
        champion = find_champion(tournament(n))
        total += champion
        check = (check * 31 + champion) % 1000000007
    print(f"20000 random tournaments: champions total {total}, checksum {check}")


main()
