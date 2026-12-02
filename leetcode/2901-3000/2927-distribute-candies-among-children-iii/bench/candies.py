# LeetCode #2927: Distribute Candies Among Children III -- the bench's
# Python mirror (candies.kara here): the ★ arm, inclusion and exclusion,
# over the same 200000 cases.

seed = 2927


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def distribute_candies(n, limit):
    ways = 0
    picks = [1, 3, 3, 1]
    for k in range(4):
        rest = n - k * (limit + 1)
        if rest < 0:
            break
        free = (rest + 2) * (rest + 1) // 2
        if k % 2 == 0:
            ways += picks[k] * free
        else:
            ways -= picks[k] * free
    return ways


def main():
    count, rounds = 200000, 50
    cases = []
    for c in range(count):
        hi = next_random()
        n = 1 + (hi * 32768 + next_random()) % 100000000
        if c % 2 == 0:
            hi = next_random()
            limit = 1 + (hi * 32768 + next_random()) % 100000000
        else:
            limit = max(n // 3 + next_random() % 1000 - 500, 1)
        cases.append((n, limit))
    check = 0
    for rnd in range(rounds):
        for n, limit in cases:
            check = (check * 31 + distribute_candies(n, limit) % 1000000007 + rnd) % 1000000007
    print(f"{count} cases, {rounds} rounds: checksum {check}")


main()
