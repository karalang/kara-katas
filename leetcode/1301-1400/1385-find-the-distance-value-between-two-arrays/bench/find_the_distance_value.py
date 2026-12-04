# LeetCode #1385 bench -- Python: the ★ arm: arr2 sorted, then for each
# value of arr1 the first value of arr2 at or past x - d found by binary
# search; x counts when there is none or it lies past x + d.

from bisect import bisect_left


def find_the_distance_value(arr1, arr2, d):
    s = sorted(arr2)
    count = 0
    for x in arr1:
        at = bisect_left(s, x - d)
        if at == len(s) or s[at] > x + d:
            count += 1
    return count


seed = 1385


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    n = 500
    arr1 = []
    arr2 = []
    for _ in range(n):
        arr1.append(next_random() % 2001 - 1000)
        arr2.append(next_random() % 2001 - 1000)
    check = 0
    for _ in range(40000):
        seed = (seed + check) % 2147483648
        i = next_random() % n
        arr1[i] = next_random() % 2001 - 1000
        j = next_random() % n
        arr2[j] = next_random() % 2001 - 1000
        d = next_random() % 101
        check = (check * 131 + find_the_distance_value(arr1, arr2, d)) % 1000000007
    print(f"40000 rounds over 500 by 500 values: checksum {check}")


main()
