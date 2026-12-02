# LeetCode #1872: Stone Game VIII -- the bench in Python: the same ★
# algorithm and workload as stone_game_viii.kara.


def stone_game_viii(stones):
    n = len(stones)
    prefix = stones[:]
    for i in range(1, n):
        prefix[i] += prefix[i - 1]
    best = prefix[n - 1]
    for i in range(n - 2, 0, -1):
        best = max(best, prefix[i] - best)
    return best


seed = 1872


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    lists = [[next_random() % 20001 - 10000 for _ in range(10000)] for _ in range(200)]
    check = 0
    for call in range(10000):
        diff = stone_game_viii(lists[(check * 7 + call) % 200])
        check = ((check * 31 + diff) % 1000000007 + 1000000007) % 1000000007
    print(f"10000 calls: checksum {check}")


main()
