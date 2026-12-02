# LeetCode #3021 -- the ★ arm's mirror: half the n * m pairs, rounded
# down, have an odd sum, and Alice wins exactly those.


def flower_game(n, m):
    return n * m // 2


def main():
    first = flower_game(3, 2)
    second = flower_game(1, 1)
    print(f"{first} {second}")
    print(f"{flower_game(100000, 100000)} {flower_game(100000, 1)} {flower_game(99999, 99999)}")
    seed = 3021

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + nr() % 1000
        m = 1 + nr() % 1000
        pairs = flower_game(n, m)
        total += pairs
        check = (check * 31 + pairs) % 1000000007
    print(f"20000 random games: {total} pairs, checksum {check}")


main()
