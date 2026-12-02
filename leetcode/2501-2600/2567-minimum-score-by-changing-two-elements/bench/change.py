# LeetCode #2567 bench, Python: the ★ arm (sort, then the least spread
# left after changing two ends) over 600 arrays of 3000 numbers, 10
# passes.


def minimize_sum(nums):
    a = sorted(nums)
    n = len(a)
    return min(a[n - 1] - a[2], a[n - 3] - a[0], a[n - 2] - a[1])


seed = 2567


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    hi = next_random()
    return hi * 32768 + next_random()


arrays = [[wide_random() % 1000000000 + 1 for _ in range(3000)] for _ in range(600)]
n = len(arrays)
check = 0
for p in range(10):
    for a in arrays:
        a[next_random() % 3000] += p
    start = check % n
    for i in range(n):
        v = minimize_sum(arrays[(start + i) % n])
        check = (check * 31 + v + p) % 1000000007
print(f"10 passes over 600 arrays of 3000 numbers: checksum {check}")
