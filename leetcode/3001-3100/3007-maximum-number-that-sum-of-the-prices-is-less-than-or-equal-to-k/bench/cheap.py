# LeetCode #3007: Maximum Number That Sum of the Prices Is Less Than or
# Equal to K -- the bench twin of cheap.kara: the prices of 1 to n summed
# bit by bit, and a binary search for the largest n within k.


def accumulated(n, x):
    total = 0
    j = x - 1
    while j < 60 and (1 << j) <= n:
        cycle = 1 << (j + 1)
        half = 1 << j
        total += (n + 1) // cycle * half + max((n + 1) % cycle - half, 0)
        j += x
    return total


def find_maximum_number(k, x):
    lo, hi = 0, 1 << 56
    while lo < hi:
        mid = lo + (hi - lo + 1) // 2
        if accumulated(mid, x) <= k:
            lo = mid
        else:
            hi = mid - 1
    return lo


seed = 3007


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, rounds = 50000, 2
    cases = []
    for _ in range(count):
        k = 0
        for _ in range(15):
            k = k * 10 + next_random() % 10
        cases.append((max(k, 1), 1 + next_random() % 8))
    check = 0
    for rnd in range(rounds):
        for k, x in cases:
            check = (check * 31 + find_maximum_number(k, x) % 1000000007 + rnd) % 1000000007
    print(f"{count} cases of 15 digits, {rounds} rounds: checksum {check}")


main()
