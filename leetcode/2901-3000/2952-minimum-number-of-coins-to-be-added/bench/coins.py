# LeetCode #2952: Minimum Number of Coins to be Added -- Python mirror of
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
    count, rounds = 20000, 10
    cases = []
    for _ in range(count):
        coins = [1 + (next_random() * 32768 + next_random()) % 100000 for _ in range(500)]
        target = 1 + (next_random() * 32768 + next_random()) % 1000000000
        cases.append((coins, target))
    check = 0
    for rnd in range(rounds):
        for coins, target in cases:
            check = (check * 31 + minimum_added_coins(coins, target) + rnd) % 1000000007
    print(f"{count} purses of 500 coins, {rounds} rounds: checksum {check}")


main()
