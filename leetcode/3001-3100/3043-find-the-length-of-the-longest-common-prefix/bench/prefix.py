# LeetCode #3043 -- the bench twin of prefix.py.


def digit_count(x):
    count = 0
    while x > 0:
        x //= 10
        count += 1
    return count


def longest_common_prefix(arr1, arr2):
    prefixes = set()
    for x in arr1:
        p = x
        while p > 0:
            prefixes.add(p)
            p //= 10
    best = 0
    for y in arr2:
        p = y
        while p > 0 and p not in prefixes:
            p //= 10
        best = max(best, digit_count(p))
    return best


seed = 3043


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_list(size):
    out = []
    for _ in range(size):
        length = 5 + nr() % 4
        x = 0
        for _ in range(length):
            x = x * 10 + 1 + nr() % 9
        out.append(x)
    return out


def main():
    count, size, rounds = 10, 50000, 5
    cases = []
    for _ in range(count):
        arr1 = random_list(size)
        arr2 = random_list(size)
        cases.append((arr1, arr2))
    check = 0
    for rnd in range(rounds):
        for arr1, arr2 in cases:
            check = (check * 31 + longest_common_prefix(arr1, arr2) + rnd) % 1000000007
    print(f"{count} cases of {size} numbers a side, {rounds} rounds: checksum {check}")


main()
