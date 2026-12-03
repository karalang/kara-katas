# LeetCode #2698: Find the Punishment Number of an Integer -- benchmark.
# The ★ arm's split of the square by powers of ten. The same workload as
# punish.kara, punish.rs, punish.c and go-seq/main.go.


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
    total = 0
    for i in range(1, n + 1):
        if splits(i * i, i):
            total += i * i
    return total


seed = 2698


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    check = 0
    for p in range(500):
        n = next_random() % 10000 + 1
        check = (check * 1009 + punishment_number(n) + p) % 1000000007
    print(f"500 passes of n up to 10000: checksum {check}")


main()
