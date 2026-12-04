# LeetCode #1385: Find the Distance Value Between Two Arrays -- Python
# mirror of the ★ arm: arr2 sorted once; for each value of arr1, a binary
# search for the first of arr2 at least x - d, and x counts when there is
# none or it is past x + d.

from bisect import bisect_left

seed = 1385


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def find_the_distance_value(arr1, arr2, d):
    s = sorted(arr2)
    count = 0
    for x in arr1:
        at = bisect_left(s, x - d)
        if at == len(s) or s[at] > x + d:
            count += 1
    return count


def values(length, reach):
    return [next_random() % (2 * reach + 1) - reach for _ in range(length)]


def main():
    shown = [
        find_the_distance_value([4, 5, 8], [10, 9, 1, 8], 2),
        find_the_distance_value([1, 4, 2, 3], [-4, -3, 6, 10, 20, 30], 3),
        find_the_distance_value([2, 1, 100, 3], [-5, -2, 10, -3, 7], 6),
        find_the_distance_value([3, 5, 7], [5], 0),
        find_the_distance_value([-1000, 1000], [0], 100),
        find_the_distance_value([-1000, -900, 900, 1000], [-1000, 1000], 100),
    ]
    print(" ".join(map(str, shown)))
    arr1 = values(500, 1000)
    arr2 = values(500, 1000)
    check = 0
    total = 0
    for d in [0, 1, 10, 50, 100]:
        got = find_the_distance_value(arr1, arr2, d)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"500 by 500 at five d: {total} in all, checksum {check}")
    check = 0
    total = 0
    for c in range(2000):
        reach = 1000 if c % 2 == 0 else 30
        n = 1 + next_random() % 60
        m = 1 + next_random() % 60
        arr1 = values(n, reach)
        arr2 = values(m, reach)
        d = next_random() % 101
        got = find_the_distance_value(arr1, arr2, d)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random pairs: {total} in all, checksum {check}")


main()
