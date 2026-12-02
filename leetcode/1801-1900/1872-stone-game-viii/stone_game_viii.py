# LeetCode #1872: Stone Game VIII -- the ★ arm in Python


def stone_game_viii(stones):
    n = len(stones)
    prefix = stones[:]
    for i in range(1, n):
        prefix[i] += prefix[i - 1]
    best = prefix[n - 1]
    for i in range(n - 2, 0, -1):
        best = max(best, prefix[i] - best)
    return best


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    print(f"{stone_game_viii([-1, 2, -3, 4, -5])} {stone_game_viii([7, -6, 5, 10, 5, -2, -6])} {stone_game_viii([-10, -12])}")
    print(" ".join(str(stone_game_viii(x)) for x in [[3, 4], [1, 2, 3], [5, -9, 1], [-1, -1, -1, -1], [0, 0, 0, 10000]]))
    high = [10000] * 100000
    low = [-10000] * 100000
    turns = [10000 if i % 2 == 0 else -10000 for i in range(100000)]
    print(f"the most: {stone_game_viii(high)} {stone_game_viii(low)} {stone_game_viii(turns)}")
    seed = 1872
    check = 0
    wins = 0
    for _ in range(3000):
        n = 2 + next_random() % 11
        stones = [next_random() % 41 - 20 for _ in range(n)]
        diff = stone_game_viii(stones)
        if diff > 0:
            wins += 1
        check = ((check * 31 + diff) % 1000000007 + 1000000007) % 1000000007
    print(f"3000 random cases: Alice ahead in {wins}, checksum {check}")


if __name__ == "__main__":
    main()
