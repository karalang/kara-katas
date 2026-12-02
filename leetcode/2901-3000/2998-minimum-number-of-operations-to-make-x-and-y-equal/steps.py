# LeetCode #2998: Minimum Number of Operations to Make X and Y Equal --
# the mirror of steps.kara: above y, the walk down against the four ways
# to a multiple of 5 or 11 and a division, memoized.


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


SEED = [0]


def next_random():
    SEED[0] = (SEED[0] * 1103515245 + 12345) % 2147483648
    return SEED[0] // 65536


def main():
    print(f"{minimum_operations_to_make_equal(26, 1)} {minimum_operations_to_make_equal(54, 2)} {minimum_operations_to_make_equal(25, 30)}")
    print(f"{minimum_operations_to_make_equal(10000, 1)} {minimum_operations_to_make_equal(1, 10000)} {minimum_operations_to_make_equal(9999, 1)}")
    SEED[0] = 2998
    total = 0
    check = 0
    for _ in range(1000):
        x = 1 + next_random() % 10000
        kind = next_random() % 3
        if kind == 1:
            x = 5 * (1 + x % 2000)
        elif kind == 2:
            x = 11 * (1 + x % 909)
        y = 1 + next_random() % 10000
        steps = minimum_operations_to_make_equal(x, y)
        total += steps
        check = (check * 31 + steps) % 1000000007
    print(f"1000 random pairs: steps {total}, checksum {check}")


main()
