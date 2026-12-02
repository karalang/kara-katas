# LeetCode #3021: Alice and Bob Playing Flower Game -- the bench twin of
# flowers.kara: half the n * m pairs, rounded down, have an odd sum.


def flower_game(n, m):
    return n * m // 2


def main():
    count, rounds = 1000000, 10
    seed = 3021
    games = []
    for _ in range(count):
        seed = (seed * 1103515245 + 12345) % 2147483648
        n = 1 + (seed // 65536) % 100000
        seed = (seed * 1103515245 + 12345) % 2147483648
        m = 1 + (seed // 65536) % 100000
        games.append((n, m))
    check = 0
    for rnd in range(rounds):
        for n, m in games:
            check = (check * 31 + flower_game(n, m) + rnd) % 1000000007
    print(f"{count} games, {rounds} rounds: checksum {check}")


main()
