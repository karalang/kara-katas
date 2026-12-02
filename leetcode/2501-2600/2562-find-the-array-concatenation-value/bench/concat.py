# LeetCode #2562 bench, Python: the ★ arm (two pointers, each pair joined
# by shifting the first left by the last one's digits) over 2000 arrays
# of 999 numbers, 10 passes.


def shift(x):
    p = 10
    while p <= x:
        p *= 10
    return p


def find_the_array_conc_val(nums):
    value = 0
    i, j = 0, len(nums) - 1
    while i < j:
        value += nums[i] * shift(nums[j]) + nums[j]
        i += 1
        j -= 1
    if i == j:
        value += nums[i]
    return value


seed = 2562


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


arrays = [[next_random() % 10000 + 1 for _ in range(999)] for _ in range(2000)]
n = len(arrays)
check = 0
for p in range(10):
    for a in arrays:
        a[next_random() % 999] += p
    start = check % n
    for i in range(n):
        v = find_the_array_conc_val(arrays[(start + i) % n])
        check = (check * 31 + v + p) % 1000000007
print(f"10 passes over 2000 arrays of 999 numbers: checksum {check}")
