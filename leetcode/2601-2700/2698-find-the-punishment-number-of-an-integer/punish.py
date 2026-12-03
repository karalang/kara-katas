# LeetCode #2698: Find the Punishment Number of an Integer -- mirror of
# the ★ arm, punish.kara. x splits to target when its last digits, cut
# off at some power of ten, plus a split of what is left reach it.


def splits(x, target):
    if target < 0:
        return False
    if x == target:
        return True
    p = 10
    while p <= x:
        if splits(x // p, target - x % p):
            return True
        p *= 10
    return False


def punishment_number(n):
    return sum(i * i for i in range(1, n + 1) if splits(i * i, i))


seed = 2698


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    for n in [10, 37, 1, 9, 100, 1000]:
        print(f"{n} -> {punishment_number(n)}")
    total = check = 0
    for _ in range(60):
        n = next_random() % 1000 + 1
        a = punishment_number(n)
        total += a
        check = (check * 1009 + a + n) % 1000000007
    print(f"60 random n: total {total}, checksum {check}")


main()
