# LeetCode #3007: Maximum Number That Sum of the Prices Is Less Than or
# Equal to K -- mirrors cheap.kara: the prices of 1 to n summed bit by
# bit, and a binary search for the largest n within k.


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


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    first = find_maximum_number(9, 1)
    second = find_maximum_number(7, 2)
    print(f"{first} {second} {find_maximum_number(1, 8)}")
    most = [find_maximum_number(1000000000000000, x) for x in range(1, 9)]
    print(f"{most}")
    seed = [3007]
    check = 0
    for _ in range(2000):
        digits = 1 + next_random(seed) % 15
        k = 0
        for _ in range(digits):
            k = k * 10 + next_random(seed) % 10
        k = max(k, 1)
        x = 1 + next_random(seed) % 8
        num = find_maximum_number(k, x)
        check = (check * 31 + num % 1000000007) % 1000000007
    print(f"2000 random cases: checksum {check}")


main()
