# LeetCode #2554: Maximum Number of Integers to Choose From a Range I --
# Python twin of bench/choose.kara: the ★ arm, the smallest allowed
# integers taken while the sum stays within maxSum.


def max_count(banned, n, max_sum):
    barred = set(banned)
    total = 0
    count = 0
    for i in range(1, n + 1):
        if i in barred:
            continue
        if total + i > max_sum:
            break
        total += i
        count += 1
    return count


seed = 2554


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


cases = [[next_random() % 10000 + 1 for _ in range(5000)] for _ in range(200)]
n = len(cases)
check = 0
for p in range(5):
    start = check % n
    max_sum = 1000000 + p * 10000000
    for i in range(n):
        a = max_count(cases[(start + i) % n], 10000, max_sum)
        check = (check * 31 + a + p) % 1000000007
print(f"5 passes over 200 cases with n = 10000: checksum {check}")
