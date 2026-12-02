# LeetCode #3091 -- the ★ arm's mirror: the array ends as copies of one
# value x, x - 1 increases then ceil(k / x) - 1 duplicates, every x from
# 1 to k tried.


def min_operations(k):
    return min((x - 1) + (k + x - 1) // x - 1 for x in range(1, k + 1))


def main():
    print(f"{min_operations(11)} {min_operations(1)}")
    print(f"{min_operations(100000)} {min_operations(99856)} {min_operations(99857)}")
    seed = 3091

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    total = 0
    check = 0
    for i in range(2200):
        k = i + 1 if i < 2000 else 1 + nr() % 100000
        ops = min_operations(k)
        total += ops
        check = (check * 31 + ops) % 1000000007
    print(f"2200 values of k: operations sum {total}, checksum {check}")


main()
