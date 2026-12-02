# LeetCode #2998: Minimum Number of Operations to Make X and Y Equal --
# the bench: 1000000 random pairs up to 10^4, LeetCode's most, answered 20
# times by ★.


def fewest(x, y, memo):
    if x <= y:
        return y - x
    if x in memo:
        return memo[x]
    best = x - y
    for d in (5, 11):
        down = x % d
        best = min(best, down + 1 + fewest(x // d, y, memo))
        best = min(best, d - down + 1 + fewest(x // d + 1, y, memo))
    memo[x] = best
    return best


def minimum_operations_to_make_equal(x, y):
    return fewest(x, y, {})


SEED = [2998]


def next_random():
    SEED[0] = (SEED[0] * 1103515245 + 12345) % 2147483648
    return SEED[0] // 65536


def main():
    count, rounds = 1000000, 20
    cases = []
    for _ in range(count):
        x = 1 + next_random() % 10000
        y = 1 + next_random() % 10000
        cases.append((x, y))
    check = 0
    for rnd in range(rounds):
        for x, y in cases:
            check = (check * 31 + minimum_operations_to_make_equal(x, y) + rnd) % 1000000007
    print(f"{count} pairs up to 10000, {rounds} rounds: checksum {check}")


main()
