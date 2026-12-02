# LeetCode #2952: Minimum Number of Coins to be Added -- mirror of
# coins.kara (★): greedy over the coins sorted, a coin of reach + 1
# added whenever the next coin leaves a gap.


def minimum_added_coins(coins, target):
    s = sorted(coins)
    reach = 0
    added = 0
    i = 0
    while reach < target:
        if i < len(s) and s[i] <= reach + 1:
            reach += s[i]
            i += 1
        else:
            reach += reach + 1
            added += 1
    return added


seed = 2952


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    print(f"{minimum_added_coins([1, 4, 10], 19)} {minimum_added_coins([1, 4, 10, 5, 7, 19], 19)} {minimum_added_coins([1, 1, 1], 20)}")
    many = [1 + (next_random() * 32768 + next_random()) % 100000 for _ in range(100000)]
    big = [100000] * 100000
    print(f"{minimum_added_coins(many, 100000)} {minimum_added_coins(big, 100000)}")
    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random() % 100
        top = [10, 1000, 100000][next_random() % 3]
        coins = [1 + (next_random() * 32768 + next_random()) % top for _ in range(n)]
        target = 1 + (next_random() * 32768 + next_random()) % 100000
        added = minimum_added_coins(coins, target)
        total += added
        check = (check * 31 + added) % 1000000007
    print(f"20000 random cases: {total} coins added, checksum {check}")


main()
