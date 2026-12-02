# LeetCode #2568 bench, Python: the ★ arm (the least power of two missing
# from a set of the numbers) over 100 arrays of 10000 numbers, 10 passes.


def min_impossible_or(nums):
    present = set(nums)
    p = 1
    while p in present:
        p *= 2
    return p


seed = 2568


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    hi = next_random()
    return hi * 32768 + next_random()


def draw():
    if next_random() % 2 == 0:
        return 1 << (next_random() % 20)
    return wide_random() % 1000000000 + 1


arrays = [[draw() for _ in range(10000)] for _ in range(100)]
n = len(arrays)
check = 0
for p in range(10):
    for a in arrays:
        at = next_random() % 10000
        a[at] = 1 << (next_random() % 20)
    start = check % n
    for i in range(n):
        v = min_impossible_or(arrays[(start + i) % n])
        check = (check * 31 + v + p) % 1000000007
print(f"10 passes over 100 arrays of 10000 numbers: checksum {check}")
