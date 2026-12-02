# LeetCode #2929: Distribute Candies Among Children II -- the bench's
# Python mirror (candies.kara here): the ★ arm, the first share swept,
# over the same 200 cases.

seed = 2929


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def distribute_candies(n, limit):
    ways = 0
    for a in range(min(n, limit) + 1):
        s = n - a
        low = max(s - limit, 0)
        high = min(s, limit)
        if low <= high:
            ways += high - low + 1
    return ways


def main():
    count, rounds = 200, 2
    cases = []
    for c in range(count):
        hi = next_random()
        n = 1 + (hi * 32768 + next_random()) % 1000000
        if c % 2 == 0:
            hi = next_random()
            limit = 1 + (hi * 32768 + next_random()) % 1000000
        else:
            limit = max(n // 3 + next_random() % 1000 - 500, 1)
        cases.append((n, limit))
    check = 0
    for rnd in range(rounds):
        for n, limit in cases:
            check = (check * 31 + distribute_candies(n, limit) % 1000000007 + rnd) % 1000000007
    print(f"{count} cases, {rounds} rounds: checksum {check}")


main()
